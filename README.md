# MemorySmith

**Selective long-term conversational memory under a fixed budget**

MemorySmith asks:

> **If an assistant cannot keep an entire conversation forever, what should it remember, what should it retrieve, and what should it allow to become stale?**

The project uses the official **LoCoMo** long-term conversational-memory benchmark.

LoCoMo contains ten long conversations split across many sessions and provides question-answer annotations with supporting dialogue-turn IDs. That lets MemorySmith evaluate the memory system directly instead of inventing a subjective memory score.

## Core experiment

Three memory strategies see the same conversation:

```text
Full history
    ↓
index every turn

Recency memory
    ↓
keep last N turns

Selective memory
    ↓
score importance + novelty
    ↓
keep best N turns
```

Then a query arrives:

```text
question
   ↓
retrieve top-k retained memories
   ↓
compare retrieved dialogue IDs
with LoCoMo gold evidence IDs
```

The central question is:

> **At the same memory budget, does selective retention preserve more useful evidence than a last-N-turn buffer?**

## Why this is different from ordinary RAG

Normal RAG usually assumes the complete document collection remains available.

MemorySmith intentionally introduces **forgetting**:

```text
conversation keeps growing
        ↓
memory budget stays fixed
        ↓
some past turns must be evicted
```

So the project distinguishes:

```text
Was the evidence forgotten?

or

Was it remembered but retrieved badly?
```

## Dataset

Download the official LoCoMo release:

```bash
python scripts/download_locomo.py \
  --output data/locomo10.json
```

Each conversation contains chronologically ordered sessions. Individual turns carry dialogue IDs such as:

```text
D1:3
D8:17
```

and the QA annotations point to these IDs as supporting evidence.

## Selective retention policy

The base policy is intentionally transparent.

Each turn receives an ingestion-time score from:

```text
importance
+ novelty
+ recency
```

### Importance

Signals include:

- self-related statements such as `I`, `my`, `our`
- preferences: `like`, `love`, `prefer`
- plans and goals
- work, relationships and life-state terms
- event verbs such as `visited`, `joined`, `started`
- dates and temporal expressions

### Novelty

A new turn receives more value when it is lexically different from already retained memories.

### Recency

A small recency term prevents the store from becoming completely frozen around very old information.

Crucially, **the future QA question is never used when deciding what to retain**.

## Evaluation

Run:

```bash
python scripts/run_locomo_retrieval.py \
  --data data/locomo10.json \
  --output-dir experiments/locomo \
  --budgets 25 50 100 \
  --k 5
```

The comparison is:

| Strategy | Budget |
|---|---:|
| Full-history TF-IDF | all turns |
| Recency | 25 |
| Selective | 25 |
| Recency | 50 |
| Selective | 50 |
| Recency | 100 |
| Selective | 100 |

### Memory Coverage

How much gold evidence survives the memory budget?

```text
retained gold evidence
----------------------
all gold evidence
```

### Evidence Hit@5

Did the retrieved context contain at least one supporting turn?

### Evidence Recall@5

What fraction of all supporting turns were retrieved?

This is especially useful for questions whose answer depends on more than one past turn.

## Update-aware memory

Long-term memory also needs to handle changing facts.

For example:

```text
Earlier:
"I live in Pune."

Later:
"I moved to Mumbai."
```

The optional state layer stores:

```text
city = Pune    [inactive]
      ↓ superseded by
city = Mumbai  [active]
```

instead of retrieving both values as equally current.

Run the controlled demo:

```bash
python scripts/run_update_demo.py \
  --output experiments/controlled_update_summary.json
```

This is a software sanity check, not a LoCoMo result.

## Export contexts for an LLM

The core benchmark evaluates retrieval so that an API is not required.

If you later want to test answer generation:

```bash
python scripts/export_contexts.py \
  --data data/locomo10.json \
  --budget 50 \
  --k 5 \
  --output experiments/contexts.json
```

Each record contains:

- question
- gold answer
- gold evidence IDs
- selected memory context

You can then use the same contexts with a local model or an API without changing the memory experiment.

## Interactive explorer

```bash
python -m pip install -e ".[app]"
streamlit run app/streamlit_app.py
```

Choose a conversation, memory budget and query to inspect which turns survive and which ones are retrieved.

## Repository layout

```text
.
├── configs/
├── docs/
├── experiments/
├── scripts/
│   ├── download_locomo.py
│   ├── run_locomo_retrieval.py
│   ├── export_contexts.py
│   ├── make_smoke_locomo.py
│   └── run_update_demo.py
├── src/memorysmith/
│   ├── locomo.py
│   ├── scoring.py
│   ├── memory.py
│   ├── retrieval.py
│   ├── evaluation.py
│   └── profile.py
├── app/
└── tests/
```

## Installation

```bash
python -m pip install -e ".[dev]"
pytest -q
```

## Smoke test

A tiny LoCoMo-shaped fixture is included only for pipeline testing:

```bash
python scripts/make_smoke_locomo.py \
  --output data/smoke_locomo.json

python scripts/run_locomo_retrieval.py \
  --data data/smoke_locomo.json \
  --output-dir data/smoke_results \
  --budgets 3 5 \
  --k 2
```

Smoke scores must not be reported as LoCoMo benchmark results.

## What would be interesting to find?

A useful outcome does not have to be:

> selective memory beats everything.

For example:

```text
25-turn budget:
selective >> recency

100-turn budget:
difference becomes small

full history:
best evidence coverage
but larger retrieval space
```

That would show exactly when memory selection matters.

Another possible result is that selective retention preserves the right facts but TF-IDF fails to retrieve them. That tells us the next improvement should target **retrieval**, not **memory selection**.

## Limitations

- importance selection is heuristic rather than learned;
- TF-IDF misses some semantic matches;
- evidence retrieval is not the same as generated-answer correctness;
- counting turns is only an approximation of a real token memory budget;
- the explicit state-update layer does not automatically extract arbitrary mutable facts;
- persistent real-user memory would require privacy and deletion controls.

See [`docs/limitations.md`](docs/limitations.md).

## Reference

Maharana et al.  
**Evaluating Very Long-Term Conversational Memory of LLM Agents** — ACL 2024.
