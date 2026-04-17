# Experiments

## LoCoMo evidence-retention benchmark

```bash
python scripts/download_locomo.py --output data/locomo10.json

python scripts/run_locomo_retrieval.py \
  --data data/locomo10.json \
  --output-dir experiments/locomo \
  --budgets 25 50 100 \
  --k 5
```

Outputs:

```text
experiments/locomo/
├── qa_results.csv
└── summary.csv
```

The summary compares:

- full-history retrieval
- last-N-turn recency memory
- fixed-budget selective memory

using:

- memory coverage
- Evidence Hit@5
- Evidence Recall@5

No real LoCoMo score is committed unless the official dataset is actually run.

## Controlled state-update demo

```bash
python scripts/run_update_demo.py \
  --output experiments/controlled_update_summary.json
```

This only checks that newer values supersede older values while history remains inspectable.
