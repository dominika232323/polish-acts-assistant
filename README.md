# Polish Acts Assistant

A RAG system that answers questions about new Polish acts passed in 2026 and cites the specific
articles it relies on. Questions are asked and answered **in Polish**, like the acts. Data: 20
standalone acts from the 2026 Journal of Laws (Dziennik Ustaw), downloaded from the Sejm API
(`api.sejm.gov.pl/eli`).

```
 ingest (offline)                                   query (online)
 ────────────────                                   ──────────────
 Sejm API → PDF → parse → chunk (1 article) ─┐      question → sub-queries (if compound)
                                             ▼                        │
                          embed: dense + sparse vectors               ▼
                                             │      hybrid search: dense + sparse, RRF
                                             ▼                        │
                        Qdrant (vectors + citation metadata) ◄────────┘
                                                                      ▼ top-k articles
                                                   tool step (multi-part question or refusal):
                                                   model picks fetch_article / search_more
                                                                      ▼
                    answer + "art. 12 ustawy o … (Dz.U. 2026 poz. 1003)" ◄── LLM (JSON schema)
```

- Everything runs locally: the LLM and the embedding model in [Ollama](https://ollama.com),
  vectors in embedded [Qdrant](https://qdrant.tech) (no server, no Docker).
- Models are called through the `openai` SDK with `base_url` from `.env`, so another
  OpenAI-compatible provider is only a change in `.env`.
- No RAG framework: the whole pipeline is a few short modules in `src/acts/`.

## Contents

1. [Requirements](#requirements)
2. [Usage](#usage)
3. [Data](#data)
4. [System](#system)
5. [Evaluation](#evaluation)
6. [Project structure](#project-structure)

## Requirements

### Hardware

- **GPU**: not strictly required – Ollama falls back to CPU, but answers then take much
  longer. 6 GB VRAM is enough for the default 4b model.
- **RAM**: 8 GB minimum, 16 GB recommended.
- **Disk**: ~4 GB for the default models (+6.6 GB for 9b), ~0.4 GB for the Python
  environment, ~20 MB for the acts and the index.

### Software

- [uv](https://docs.astral.sh/uv/) – installs Python ≥ 3.12 and the dependencies into `.venv`
- [Ollama](https://ollama.com) – runs the models locally
- `make` (optional – every target is a one-line wrapper around `uv run python scripts/…`;
  `make help` lists them)

### Ollama context window

Ollama's default context window is too small for several retrieved articles, and longer prompts
are **truncated silently** – the model just does not see part of the context. Set it on the
server (Linux, systemd):

```bash
sudo systemctl edit ollama
#   [Service]
#   Environment="OLLAMA_CONTEXT_LENGTH=16384"
sudo systemctl restart ollama
```

`make check` verifies it (also visible in `ollama ps`, column CONTEXT).

## Usage

### Quick start

```bash
make setup     # install dependencies, create .env from .env.example
make pull      # download the models set in .env (once, ~4 GB)
make fetch     # download the acts into data/raw/
make ingest    # index the acts into Qdrant (~1 minute)
make check     # every step should be OK
make ask Q="Kiedy obchodzimy Dzień Inwalidy Wojennego?"
```

```
Dzień Inwalidy Wojennego obchodzimy 12 kwietnia [1].

Źródła:
  [1] art. 1 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

(retrieval 0.33s, generation 1.17s)
```

### Commands

| command | |
|---|---|
| `make help` | list all available commands |
| `make setup` | install dependencies (uv), create `.env` |
| `make pull` | download the Ollama models set in `.env` |
| `make check` | smoke test (see [below](#smoke-test)); stops at the first failure and suggests a fix |
| `make fetch` | download the acts (PDF + metadata) into `data/raw/`; `ARGS=--force` re-downloads |
| `make parse` | save the parsed text of the acts into `data/parsed/` (for checking the parser and reading the acts) |
| `make ingest` | parse → chunk → embed → Qdrant; rebuilds the collection |
| `make ask Q="…"` | answer a question with cited articles; `ARGS="-k 8 --context"` = 8 fragments, list all retrieved ones with scores |
| `make eval NAME=stage_3` | run the system on `eval/golden.jsonl` and save the run to `eval/results/`; `ARGS="--limit 5"` = first 5 questions |
| `make eval-grade` | grade the answers of the latest run manually (`RUN=eval/results/….json` for another one) |
| `make eval-report` | write `eval/report.md` for the latest run; `RUNS="a.json b.json"` compares runs with the first one |
| `make test` | unit tests (no network, no models needed) |
| `make coverage` | unit tests with a coverage report (`htmlcov/index.html`) |
| `make lint` | ruff check + format check |

`uv run python scripts/fetch_acts.py --discover` lists all standalone 2026 acts in the API.

### Settings (`.env`)

All settings are in `.env` (created from the commented `.env.example` by `make setup`, never
committed). Variables set in the shell take precedence: `LLM_MODEL=qwen3.5:9b make ask Q="…"`.

| variable | default | |
|---|---|---|
| `LLM_BASE_URL`, `LLM_API_KEY` | `http://localhost:11434/v1`, `ollama` | any OpenAI-compatible server |
| `LLM_MODEL` | `qwen3.5:4b` | `qwen3.5:9b` answers better but is slower |
| `LLM_REASONING_EFFORT` | `none` | disables qwen3.5 thinking (answers in a fraction of the time) |
| `LLM_TEMPERATURE` | `0` | reproducible answers and evaluation |
| `EMBED_MODEL` | `qwen3-embedding:0.6b` | after a change run `make ingest` – vectors of different models are not comparable |
| `EMBED_QUERY_INSTRUCTION` | instruction for qwen3-embedding | prepended to queries only; empty for other models |
| `QDRANT_URL` | `local:.qdrant` | embedded Qdrant in a directory, or `http://localhost:6333` for a server |
| `COLLECTION` | `acts2026` | |
| `TOP_K` | `5` | number of articles passed to the model |

## Data

`make fetch` downloads 20 standalone acts from Dz.U. 2026 – type "Ustawa", without amending
acts ("o zmianie"), ratifications and budget acts. The list is fixed in `src/acts/fetch.py`
(`ACTS`), so the corpus does not change when new acts appear in the API. Topics include AI
systems, space activity, data governance, personal investment accounts, Swiss franc loans,
long-term care for older people and new universities.

| file | | committed |
|---|---|---|
| `data/raw/D2026XXXX.pdf` | texts of the acts (the API serves them only as PDF) | no |
| `data/raw/acts.json` | metadata: ELI (`DU/2026/1003`), address (`Dz.U. 2026 poz. 1003`), title, dates, status, keywords | yes |
| `data/parsed/D2026XXXX.txt` | cleaned text, one paragraph per line (`make parse`) | no |

### Test set

`eval/golden.jsonl` – **157 questions** with expected answers and sources, one JSON object per
line:

```json
{"id": "easy-01", "question": "Ile Komisja ma czasu na wydanie opinii w sprawie naszego systemu AI?", "expected_answer": "…", "sources": [{"eli": "DU/2026/1003", "art": "12", "ust": "1"}], "type": "easy"}
```

- `sources` – articles that contain the answer: `eli` from `acts.json`, `art` and optional
  `ust` as strings (e.g. `"12a"`, `"479^88a"`, `"preambuła"`)
- `type` – `easy` (one article), `multi` (several sources), `oos` (out of scope: empty
  `sources`, the system should refuse)

| type | id prefix | questions | |
|---|---|---|---|
| `easy` | `easy-` | 101 | answer in one article |
| `multi` | `multi-1act-` | 24 | several articles of one act |
| `multi` | `multi-src-` | 15 | articles of two or three acts |
| `oos` | `oos-` | 17 | not answered by the acts (often close to their topics), expected answer starts with "Odmowa –" |

Every act is covered by at least 2 questions. The first 20 questions are the E1 set; the rest
were added for E2, each written from the text of the act and checked against the indexed
chunks. The set is frozen – every run stores its hash, and the report warns when runs used
different versions.

`make test` checks the format of the file (`tests/test_golden.py`).

## System

### Parsing

`src/acts/parse.py` turns a PDF into paragraphs of clean text with PyMuPDF. Acts in Dziennik
Ustaw have a regular layout, which the parser relies on:

- every text block is one paragraph – an article (`Art. 12. 1. …`), a paragraph of an article
  (`2. …`), a point (`1) …`) or a heading (`Rozdział 1`); paragraphs split by a page break
  are joined back;
- the act's text is set in 10 pt, so filtering by font size removes footnotes (9 pt) and the
  title header (14 pt); running page headers and the President's signature are removed by text;
- superscript article numbers are kept as `Art. 479^88a`, footnote markers are dropped,
  words hyphenated at line ends are rejoined.

### Chunking

`src/acts/chunking.py` splits every act into **one chunk per article** (1153 chunks from the
20 acts, median ~760 characters). Each chunk keeps everything needed to cite it: `eli`, `art`,
paragraph numbers (`ust`), chapter, page and the act's title and address.

- Articles quoted in provisions amending other acts („Art. 479^88a. …”) stay inside the
  amending article – the chunker tracks „ ” quotes.
- Articles longer than 1500 characters are split at paragraph / point boundaries; later
  parts start with the article's opening paragraph (`Art. 4. Użyte w ustawie określenia
  oznaczają: […]`), so they still say which article they come from.
- The preamble and annexes are separate chunks (`art` = `preambuła`, `załącznik`).
- The text sent to the embedding model starts with the act and chapter name, which gives
  context to short articles.

### Index

`make ingest` stores every chunk in Qdrant with two vectors and the chunk text and metadata as
payload:

- `dense` – the `EMBED_MODEL` embedding (cosine distance);
- `sparse` – word counts for keyword search: lower-cased words (hashed to ids) plus their
  5-letter prefixes as a crude stemmer for Polish inflection; Qdrant weights them with IDF.

An index built before the sparse vectors were added (E1) cannot be searched – run
`make ingest` again ("Dense vector dense is not found in the collection"). Embedded mode keeps the data in `.qdrant/`: no
server is needed, but **only one process can use it at a time** (do not run `make ingest`
while `make ask` or an evaluation is running). The collection is rebuilt from scratch on every
run, so no stale chunks are left after a change in chunking; point ids are derived from chunk
ids (`DU/2026/1003#art12`).

### Retrieval

`src/acts/retrieve.py` returns the `TOP_K` best chunks in two steps (E2; E1 used dense search
only):

1. **Query decomposition** – a compound question (two `?`, or phrases like ", a ", " oraz ",
   "czym różni") is split by the LLM into 2–3 standalone sub-queries; other questions are
   searched as they are, without an LLM call.
2. **Hybrid search** – every (sub-)query is searched with the dense vector (the embedding, with
   the qwen3-embedding query instruction) and the sparse one (keywords); Qdrant fuses the two
   rankings with reciprocal rank fusion (RRF). Results of sub-queries are merged round-robin
   (first hit of each, then second, …) and cut to `TOP_K`, so every part of the question gets
   its articles.

It refuses to search an index built with a different embedding model than `EMBED_MODEL`.

### Tool step

Since E3 the model can ask for more fragments with one of two tools before the final answer
(`src/acts/generate.py`):

| tool | what it does | argument |
|---|---|---|
| `fetch_article` | fetches a whole article by its number, e.g. when a fragment refers to "art. 57" that is not among the fragments | fragment and article, e.g. `"[2] art. 57"` (also `Dz.U. 2026 poz. 465 art. 57`) |
| `search_more` | a new hybrid search for the part of the question the fragments do not cover, optionally only in one act | a short query and optionally the act (`Dz.U. 2026 poz. 465`) |

- The step runs only when it can help: **before answering a multi-part question** (the
  decomposition markers or phrases like "… i kto …", "… i ile …", "też") and **after a
  refusal**. Other questions are answered exactly as in E2, without an extra LLM call.
- The model gets the fragments, the question and the list of the 20 acts, and returns JSON
  `{"enough", "tool", "arg", "act"}`. When the tool returns new fragments, they are added to the
  context and the answer is generated (again) from all of them.
- At most one tool call per question; an invalid tool reply or a tool that finds nothing never
  fails the answer – the system just answers from the fragments it has.

### Answering

`src/acts/generate.py` gives the model numbered fragments, each with its citation and chapter
(`[1] art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003), Rozdział 2 …`),
and asks it to answer only from them, in Polish (the prompt is in Polish too).

- The model returns JSON `{"answer", "citations"}` – the answer with `[n]` markers and the
  numbers of the fragments it used. Ollama constrains decoding to the JSON schema; an invalid
  answer is retried once with the error.
- **Citations are built in code** from the chunk metadata, so the model cannot invent an
  article number or an act.
- When the fragments do not contain the answer, the model replies "Wybrane ustawy z 2026 r.
  nie zawierają odpowiedzi na to pytanie." with no citations – an answer without any valid
  citation counts as a refusal.

For evaluation, `acts.generate.answer(question, settings)` returns a `RagResult`: the answer
text, `sources()` in the test set format (`[{"eli", "art"}]`), `refused`, all retrieved chunks
(`hits`), timings and `tool_steps` (the model's decision, the argument and the new fragments).

### Smoke test

`make check` checks, in order: Ollama is running, the models are downloaded, chat works, the
context window is large enough, embeddings put a related passage closer than an unrelated one,
the acts are downloaded, the index exists and matches `EMBED_MODEL`, and finally that a known
question ("Kiedy obchodzimy Dzień Inwalidy Wojennego?") is answered citing art. 1 of
Dz.U. 2026 poz. 179.

## Evaluation

**The full evaluation report is in [`eval/report.md`](eval/report.md)** (in Polish): stages 1,
2 and 3 side by side on the 157-question set. The E1 baseline report and its results are kept
in `eval/e1/`.

```bash
make eval NAME=stage_3                 # run → eval/results/<date>_stage_3.json
make eval-grade                        # grade the answers of the latest run
make eval-report RUNS="eval/results/2026-12-06_0145_stage_1.json eval/results/2026-12-06_2259_stage_2.json eval/results/2026-12-21_0150_stage_3.json"
```

### E2: stage 1 vs stage 2

| run | retrieval | file |
|---|---|---|
| `stage_1` | dense search (E1 system) | `eval/results/2026-12-06_0145_stage_1.json` |
| `stage_2` | hybrid dense + sparse search (RRF) with query decomposition | `eval/results/2026-12-06_2259_stage_2.json` |

Both runs: the same 157 questions, `qwen3.5:4b` at temperature 0, `qwen3-embedding:0.6b`,
`TOP_K=5` (about 3,300 characters of context per question).

| metric | stage 1 | stage 2 |
|---|---|---|
| accuracy (manual grade) | **73.2%** | 70.7% |
| – easy / multi / oos | **82.2%** / **38.5%** / 100% | 80.2% / 33.3% / 100% |
| retrieval recall@5 | 76.7% | **77.1%** |
| – easy / multi | **85.2%** / 54.9% | 83.2% / **61.3%** |
| MRR | 0.660 | **0.688** |
| false refusals | 12.1% | **7.9%** |
| mean time per question | 3.87 s | 2.97 s |

- Stage 2 finds more of the needed articles for multi-part questions, but accuracy did not
  improve: the 4b model often answers only one part of the question or mixes up the facts.
- The sparse search sometimes pushes the right article out of the top 5 for simple questions.
- Fewer false refusals – but most of those questions now get a wrong answer instead.
- Stage 2 includes two changes at once (hybrid search and query decomposition), so their
  effects are not separated.
- The time difference comes mostly from different conditions of the two runs (machine load),
  not from the change – decomposition adds an LLM call.

### E3: stage 2 vs stage 3

| run | answering | file |
|---|---|---|
| `stage_2` | top-k fragments → answer (E2 system) | `eval/results/2026-12-06_2259_stage_2.json` |
| `stage_3` | top-k fragments → **model-chosen tool** (`fetch_article` / `search_more`) → answer | `eval/results/2026-12-21_0150_stage_3.json` |

The tool step is the only change: the same 157 questions, models, temperature 0, `TOP_K=5`,
retrieval and answer prompt as in stage 2.

| metric | stage 2 | stage 3 |
|---|---|---|
| accuracy (manual grade) | 70.7% | **72.6%** |
| – easy / multi / oos | 80.2% / 33.3% / 100% | **81.2%** / **38.5%** / 100% |
| retrieval recall@5 | 77.1% | **78.9%** |
| – easy / multi | 83.2% / 61.3% | **84.2%** / **65.2%** |
| MRR | 0.688 | 0.689 |
| false refusals | 7.9% | **6.4%** |
| errors: retrieval / generation / false refusal | 27 / 9 / 10 | **25** / 9 / **9** |
| tool step (share of questions) | – | 48.4% (54 multi-part, 22 after a refusal) |
| tool returned new fragments (share of steps) | – | 39.5% |
| context per question | 3,254 chars | 3,531 chars |
| mean / median time per question | **2.97 / 2.47 s** | 4.16 / 3.71 s |

- A small gain: 4 questions fixed (`easy-25`, `multi-1act-04`, `multi-1act-19`,
  `multi-src-08`), 1 broken (`multi-src-01`); 145 of 157 answers are identical to earlier runs.
- `search_more` works better than `fetch_article`: it returned new fragments in 24 of 30
  calls and fixed most of the questions, mainly thanks to the act filter. `fetch_article` did so
  in only 6 of 19 – the model often asks for an article number that does not exist or is already
  in the context.
- In 27 tool steps the model decided the fragments were enough, and new fragments often did not
  change the answer: retrieval errors still dominate (25 of 43 wrong answers).
- Out-of-scope questions are still all refused: searching again after a refusal did not lead to
  invented answers.
- The cost: about 40% more time per question (one or two extra LLM calls in half of the
  questions) and about 9% more context.

**A run** calls the system directly (`acts.generate.answer`) on every question of the golden
set and saves one JSON file with everything needed to reproduce and compare it: all settings,
the Ollama digests of the models, the git commit, a hash of the test set and per-question
results (answer, cited and retrieved articles, metrics, time, manual grade). Both models are
loaded before the first question, so the load time does not count.

**Metrics** compare sources at the article level (`eli` + `art`):

| metric | |
|---|---|
| manual accuracy | correct answer or correct refusal (`make eval-grade`) |
| retrieval recall@k, MRR | expected articles among the retrieved chunks – tells retrieval errors from generation errors |
| citation recall / precision | expected articles among the cited ones / cited articles that are expected |
| correct refusals | out-of-scope questions answered with a refusal |
| false refusals | in-scope questions answered with a refusal |
| answer similarity, ROUGE-L | embedding cosine similarity and word overlap with `expected_answer` (in-scope only) |
| context, time | characters of retrieved text passed to the model; mean and median time per question |

**Manual grading** asks for 1 (correct / correct refusal) or 0 (wrong) and, for wrong
answers, an error category: retrieval, generation, false refusal or answered out of scope (the
likely one is suggested). Progress is saved after every answer. A new run copies grades from
earlier runs where the answer to the same question is identical, so only changed answers need
grading.

**The report** shows the runs and their settings, the metrics overall and per question type,
error categories, and – when comparing – the difference to the previous run and the questions
whose grade, recall, citations or refusal changed between consecutive runs. It warns when runs used a different version
of the test set or different questions.

## Project structure

```
src/acts/
  config.py        shared paths and settings from .env
  llm.py           OpenAI SDK clients, chat completion
  embeddings.py    document and query embeddings
  check.py         environment smoke test
  fetch.py         downloading acts from the Sejm ELI API
  parse.py         PDF of an act → paragraphs of clean text
  chunking.py      paragraphs → chunks: one article per chunk, long ones split
  store.py         Qdrant: collection, dense + sparse vectors, hybrid search, article lookup
  ingest.py        parse → chunk → embed → Qdrant
  retrieve.py      question → sub-queries → top-k chunks
  generate.py      prompt, JSON answer, tool step, citations built from metadata
  evaluate.py      evaluation runs: metrics, saving, copying grades
  report.py        evaluation report (Markdown, in Polish)
scripts/
  pull_models.py   download Ollama models (make pull)
  check_env.py     smoke test (make check)
  fetch_acts.py    download the acts (make fetch)
  parse_acts.py    save parsed text of the acts (make parse)
  ingest.py        index the acts (make ingest)
  ask.py           answer a question (make ask)
  eval.py          evaluation, grading and report (make eval, eval-grade, eval-report)
data/raw/          downloaded acts (PDFs not committed) + acts.json
data/parsed/       parsed text of the acts (not committed)
eval/golden.jsonl  test set (157 questions)
eval/results/      evaluation runs (one JSON file per run)
eval/report.md     evaluation report (stages 1–3)
eval/e1/           E1 baseline report and results
tests/             unit tests (no network, no models)
.env.example       settings template (copy to .env)
```
