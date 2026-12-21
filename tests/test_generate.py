import json
from dataclasses import replace

import pytest

from acts import generate as generate_module
from acts import retrieve as retrieve_module
from acts import store
from acts.chunking import Chunk
from acts.config import load_settings
from acts.generate import (
    REFUSAL,
    RESPONSE_FORMAT,
    Answer,
    GenerationError,
    RagResult,
    act_eli,
    answer,
    article_ref,
    build_messages,
    cite,
    generate,
    needs_tool_step,
    parse_answer,
)
from acts.retrieve import check_embed_model, retrieve
from acts.store import Hit, get_client, recreate_collection, upsert_chunks

META = {
    "eli": "DU/2026/1003",
    "act_title": "o systemach sztucznej inteligencji",
    "address": "Dz.U. 2026 poz. 1003",
}


def settings(**changes):
    return replace(
        load_settings(env_file=None), qdrant_url=":memory:", collection="test", **changes
    )


def hit(art: str, eli: str = "DU/2026/1003", **meta) -> Hit:
    return Hit(
        text=f"Art. {art}. Treść.", score=0.7, metadata=META | {"eli": eli, "art": art} | meta
    )


def chunk(art: str, eli: str = "DU/2026/1003") -> Chunk:
    return Chunk(text=f"Art. {art}. Treść.", eli=eli, art=art, address=META["address"])


def reply(text: str = "Opinia w 30 dni [1].", citations=(1,)) -> str:
    return json.dumps({"answer": text, "citations": list(citations)}, ensure_ascii=False)


@pytest.fixture
def fake_chat(monkeypatch):
    """Replace the LLM with canned replies; records the calls."""
    calls = []

    def install(*replies):
        queue = list(replies)

        def chat(messages, s, response_format=None):
            calls.append({"messages": messages, "response_format": response_format})

            return queue.pop(0)

        monkeypatch.setattr(generate_module, "chat", chat)

        return calls

    return install


# --------------------------------------------------------------------------- citations


@pytest.mark.parametrize(
    ("art", "expected"),
    [
        ("12", "art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)"),
        (
            "479^88a",
            "art. 479^88a ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)",
        ),
        ("preambuła", "preambuła ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)"),
        (
            "załącznik",
            "załącznik do ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)",
        ),
        (
            "załącznik 2",
            "załącznik nr 2 do ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)",
        ),
    ],
)
def test_cite(art, expected):
    assert cite(META | {"art": art}) == expected


def test_messages_number_fragments_with_citation_and_chapter():
    messages = build_messages("Pytanie?", [hit("12", chapter="Rozdział 2 Komisja"), hit("13")])
    user = messages[1]["content"]

    assert messages[0]["role"] == "system"
    assert (
        "[1] art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003), Rozdział 2 Komisja\nArt. 12. Treść."
        in user
    )
    assert "[2] art. 13 ustawy" in user
    assert user.endswith("Pytanie: Pytanie?")


# --------------------------------------------------------------------------- parsing


def test_parse_answer():
    assert parse_answer(reply(" Tak [2]. ", [2])) == Answer(text="Tak [2].", citations=[2])


def test_parse_answer_repairs_citation_strings():
    assert parse_answer('{"answer": "x", "citations": ["[2]", "3"]}').citations == [2, 3]


def test_parse_answer_without_citations_is_a_refusal():
    assert parse_answer('{"answer": "x"}').citations == []


@pytest.mark.parametrize(
    "content", ["nie JSON", "[1, 2]", '{"citations": [1]}', '{"answer": "x", "citations": 1}']
)
def test_parse_answer_rejects_invalid(content):
    with pytest.raises(ValueError):
        parse_answer(content)


# --------------------------------------------------------------------------- generation


def test_generate_uses_json_schema(fake_chat):
    calls = fake_chat(reply())

    assert generate("Ile dni?", [hit("12")], settings()) == Answer("Opinia w 30 dni [1].", [1])
    assert calls[0]["response_format"] == RESPONSE_FORMAT


def test_generate_retries_once_with_the_error(fake_chat):
    calls = fake_chat("zepsuty", reply())

    assert generate("Ile dni?", [hit("12")], settings()).citations == [1]
    assert len(calls) == 2
    assert calls[1]["messages"][-2] == {"role": "assistant", "content": "zepsuty"}
    assert "Niepoprawny JSON" in calls[1]["messages"][-1]["content"]


def test_generate_gives_up_after_retry(fake_chat):
    fake_chat("zepsuty", "nadal zepsuty")

    with pytest.raises(GenerationError):
        generate("Ile dni?", [hit("12")], settings())


def test_generate_without_hits_refuses_without_calling_the_model(fake_chat):
    calls = fake_chat()

    assert generate("Ile dni?", [], settings()) == Answer(REFUSAL, [])
    assert calls == []


# --------------------------------------------------------------------------- result


def result(text: str, citations: list[int], hits: list[Hit]) -> RagResult:
    return RagResult("?", Answer(text, citations), hits, retrieve_s=0.1, generate_s=1.0)


def test_cited_joins_markers_and_list_and_drops_invalid_numbers():
    r = result("A [2]. B [7].", [1, 0], [hit("11"), hit("12"), hit("13")])

    assert r.cited == [1, 2]
    assert not r.refused
    assert [n for n, _ in r.cited_hits()] == [1, 2]


def test_no_valid_citation_is_a_refusal():
    assert result(REFUSAL, [], [hit("12")]).refused
    assert result("Coś [9].", [9], [hit("12")]).refused


def test_sources_in_golden_format_without_duplicates():
    hits = [hit("4", part=1), hit("4", part=2), hit("1", eli="DU/2026/179")]
    r = result("A [1][2][3].", [], hits)

    assert r.sources() == [{"eli": "DU/2026/1003", "art": "4"}, {"eli": "DU/2026/179", "art": "1"}]


# --------------------------------------------------------------------------- retrieval + RAG


@pytest.fixture
def index(monkeypatch):
    """In-memory Qdrant with three chunks; the query embedding is chosen per test."""
    monkeypatch.setattr(store, "_clients", {})
    monkeypatch.setattr(retrieve_module, "_acts_cache", {})
    client = get_client(":memory:")
    recreate_collection(client, "test", dim=2)
    chunks = [chunk("11"), chunk("12"), chunk("1", eli="DU/2026/179")]
    vectors = [[1.0, 0.0], [0.8, 0.6], [0.0, 1.0]]
    upsert_chunks(client, "test", chunks, vectors, embed_model="qwen3-embedding:0.6b")

    def set_query(vector):
        monkeypatch.setattr(retrieve_module, "embed_query", lambda q, s: vector)

    return set_query


def test_retrieve_returns_top_k(index):
    index([1.0, 0.1])

    assert [h.art for h in retrieve("?", settings(), k=2)] == ["11", "12"]
    assert len(retrieve("?", settings(top_k=3))) == 3


def test_retrieve_refuses_other_embedding_model(index):
    index([1.0, 0.1])

    with pytest.raises(RuntimeError, match="make ingest"):
        retrieve("?", settings(embed_model="other-model"))


def test_check_embed_model_ignores_empty_results():
    check_embed_model([], settings())


def test_retrieve_decomposes_compound_question_and_merges_round_robin(index, monkeypatch):
    monkeypatch.setattr(
        retrieve_module, "chat", lambda msgs, s, response_format=None: '{"queries": ["q1", "q2"]}'
    )
    monkeypatch.setattr(
        retrieve_module, "embed_query", lambda q, s: [1.0, 0.0] if q == "q1" else [0.0, 1.0]
    )

    hits = retrieve("Kto prowadzi OKI, a kto płaci podatek?", settings(), k=2)

    assert [h.art for h in hits] == ["11", "1"]


def test_retrieve_decomposition_falls_back_on_invalid_json(index, monkeypatch):
    index([1.0, 0.1])
    monkeypatch.setattr(retrieve_module, "chat", lambda msgs, s, response_format=None: "bad json")

    assert len(retrieve("Kto A, a kto B?", settings(), k=2)) == 2


def test_answer_runs_retrieval_and_generation(index, fake_chat):
    index([0.0, 1.0])
    calls = fake_chat(reply("12 kwietnia [1].", [1]))

    r = answer("Kiedy jest Dzień Inwalidy Wojennego?", settings(), k=1)

    assert r.answer.text == "12 kwietnia [1]."
    assert r.sources() == [{"eli": "DU/2026/179", "art": "1"}]
    assert "Art. 1. Treść." in calls[0]["messages"][1]["content"]
    assert r.retrieve_s >= 0 and r.generate_s >= 0
    assert r.tool_steps == [] and len(calls) == 1


def tool(name=None, arg="", act=None, enough=False) -> str:
    return json.dumps({"enough": enough, "tool": name, "arg": arg, "act": act})


def test_parse_answer_treats_empty_answer_as_refusal():
    assert parse_answer(reply("  ", [2])) == Answer(REFUSAL, [])


ACTS = [
    {
        "eli": "DU/2026/1003",
        "title": "o systemach sztucznej inteligencji",
        "address": "Dz.U. 2026 poz. 1003",
    },
    {"eli": "DU/2026/179", "title": "o weteranach", "address": "Dz.U. 2026 poz. 179"},
]


@pytest.mark.parametrize(
    ("text", "eli"),
    [
        ("Dz.U. 2026 poz. 179", "DU/2026/179"),
        ("Dz. U. 2026 poz 179", "DU/2026/179"),
        ("DU/2026/1003", "DU/2026/1003"),
        ("[2]", "DU/2026/179"),
        ("ustawa o weteranach", "DU/2026/179"),
        ("Dz.U. 2026 poz. 999", None),
        ("[7]", None),
        ("", None),
    ],
)
def test_act_eli_accepts_address_fragment_or_title(text, eli):
    assert act_eli(text, [hit("11"), hit("1", eli="DU/2026/179")], ACTS) == eli


@pytest.mark.parametrize(
    ("arg", "ref"),
    [
        ("[2] art. 57", ("DU/2026/179", "57")),
        ("DU/2026/1003#art12", ("DU/2026/1003", "12")),
        ("DU/2026/1003#12a", ("DU/2026/1003", "12a")),
        ("art. 57 Dz.U. 2026 poz. 179", ("DU/2026/179", "57")),
        ("[2]", None),
    ],
)
def test_article_ref_formats(arg, ref):
    assert article_ref(arg, [hit("11"), hit("1", eli="DU/2026/179")], ACTS) == ref


def test_article_ref_without_act_uses_the_only_act_of_the_fragments():
    assert article_ref("art. 4", [hit("11"), hit("12")], ACTS) == ("DU/2026/1003", "4")
    assert article_ref("art. 4", [hit("11"), hit("1", eli="DU/2026/179")], ACTS) is None


def test_answer_fetches_article_after_refusal(index, fake_chat):
    index([1.0, 0.0])
    calls = fake_chat(
        reply(REFUSAL, []), tool("fetch_article", "[1] art. 12"), reply("Z art. 12 [2].", [2])
    )

    r = answer("Pytanie?", settings(), k=1)

    assert [h.art for h in r.hits] == ["11", "12"]
    assert r.sources() == [{"eli": "DU/2026/1003", "art": "12"}]
    assert len(calls) == 3
    step = r.tool_steps[0]
    assert step["tool"] == "fetch_article" and step["trigger"] == "refusal"
    assert step["eli"] == "DU/2026/1003" and len(step["new"]) == 1
    assert "Dz.U. 2026 poz. 1003" in calls[1]["messages"][0]["content"]  # list of acts


def test_answer_keeps_refusal_when_model_says_fragments_are_enough(index, fake_chat):
    index([1.0, 0.0])
    calls = fake_chat(reply(REFUSAL, []), tool(enough=True))

    r = answer("Pytanie?", settings(), k=1)

    assert r.refused and r.answer.text == REFUSAL
    assert len(calls) == 2 and r.tool_steps[0]["tool"] is None


def test_answer_ignores_invalid_tool_reply(index, fake_chat):
    index([1.0, 0.0])
    fake_chat(reply(REFUSAL, []), "not json")

    r = answer("Pytanie?", settings(), k=1)

    assert r.refused and r.tool_steps[0]["invalid"] is True


def test_compound_question_runs_tool_step_before_answering(index, fake_chat, monkeypatch):
    monkeypatch.setattr(
        retrieve_module, "chat", lambda msgs, s, response_format=None: '{"queries": ["q"]}'
    )
    index([1.0, 0.0])
    calls = fake_chat(
        tool("search_more", "weterani", act="Dz.U. 2026 poz. 179"), reply("A [1], B [2].", [1, 2])
    )

    r = answer("Kto prowadzi A, a kto B?", settings(), k=1)

    assert [h.art for h in r.hits] == ["11", "1"]  # filtered search found the other act
    assert len(calls) == 2 and calls[1]["response_format"] == RESPONSE_FORMAT
    assert r.tool_steps[0]["trigger"] == "multi-part" and r.tool_steps[0]["eli"] == "DU/2026/179"
    assert r.sources() == [{"eli": "DU/2026/1003", "art": "11"}, {"eli": "DU/2026/179", "art": "1"}]


@pytest.mark.parametrize(
    ("question", "expected"),
    [
        ("Kto prowadzi rejestr?", False),
        ("Kto prowadzi A, a kto B?", True),
        ("Jak oblicza się podstawę podatku i ile wynosi podatek?", True),
        ("Czy spłata rat też zostanie wstrzymana?", True),
        ("Ilu członków liczy Rada?", False),
    ],
)
def test_needs_tool_step(question, expected):
    assert needs_tool_step(question) is expected
