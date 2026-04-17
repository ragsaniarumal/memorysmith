# Methodology

## Research question

Can a conversational assistant preserve useful long-term information under a fixed memory budget better than simply keeping the most recent turns?

MemorySmith separates two failure modes:

```text
forgetting failure
= gold evidence was discarded from memory

retrieval failure
= gold evidence was retained but not retrieved for the query
```

This distinction is measurable on LoCoMo because its QA annotations include the dialogue-turn IDs supporting each answer.

## Strategies

### Full-history TF-IDF

All dialogue turns are indexed.

This is not budget constrained. It serves as a lexical retrieval reference.

### Recency memory

Only the last `B` turns survive:

```text
conversation history
        ↓
last B turns
        ↓
TF-IDF retrieval
```

This is a simple short-context baseline.

### Selective memory

Every turn receives an ingestion-time retention score from three components:

```text
importance
+ novelty
+ small recency term
```

Importance is based on interpretable conversational cues such as:

- first-person/self-related statements
- preferences and plans
- relationship/work/life-state vocabulary
- event verbs
- dates and temporal expressions

Novelty is estimated with token-set Jaccard distance from already retained memories.

When the budget is exceeded, the lowest-priority memory is evicted.

The question is **not** used when deciding what to keep, preventing query-time evidence leakage into the memory-selection policy.

## Retrieval

Once a memory set is fixed, a TF-IDF retriever ranks retained dialogue turns for each question.

The base repository deliberately keeps retrieval lightweight and CPU-friendly.

A semantic embedding retriever can be added later without changing the memory-policy evaluation.

## Gold evidence normalization

LoCoMo evidence annotations refer to dialogue IDs such as:

```text
D4:13
```

Some evidence strings contain multiple IDs. MemorySmith extracts every `D<number>:<number>` occurrence and evaluates against the resulting set.

## Metrics

### Memory coverage

For each question:

```text
gold evidence turns still retained
----------------------------------
total gold evidence turns
```

This measures forgetting independently of retrieval.

### Evidence Hit@k

Whether at least one gold evidence turn occurs in the top-k retrieved memories.

### Evidence Recall@k

Fraction of all gold evidence turns present in the top-k.

## Budgets

The default experiment uses:

```text
25, 50, 100 retained turns
```

These are experiment settings, not LoCoMo constants.

## Update-aware state memory

Long-term assistants also need to handle changed facts.

The repository includes a small explicit state-memory layer:

```text
city = Pune
      ↓ later
city = Mumbai
```

The old value is preserved as history but marked inactive and linked to the newer source.

This component is tested with a controlled update demo rather than claimed as a LoCoMo benchmark result.

## Why retrieval evaluation instead of generated-answer accuracy?

Answer generation would introduce another model, prompt and judge into the experiment.

MemorySmith first measures the memory subsystem directly using gold evidence IDs.

`export_contexts.py` can then generate retrieved context packets for a later LLM answer-generation study.
