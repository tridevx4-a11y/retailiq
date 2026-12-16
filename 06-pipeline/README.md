# Automated order pipeline

**Can a repeated import corrupt the totals?**

20,584 input rows become 20,561 unique orders after 23 exact duplicates are removed. The 104 missing regions remain as Unknown. Conflicting IDs abort the load. Two successive demo imports returned the same row count. This is a full refresh and does not track changes between snapshots.

## How it works

The default stage generates a fixed-seed feed and loads SQLite in a transaction. The optional sync.py starts a temporary loopback HTTP feed from build/raw.csv, cleans it and uses PostgreSQL COPY into a staging table. A successful transaction replaces the contents of retailiq_demo.orders. Use a dedicated practice database only.

## Run from the repository root

Follow the [setup steps](../README.md#run-locally) once. Then repeat just this stage.

```sh
python 06-pipeline/main.py
```

## Try it yourself

After installing extras.txt and setting RETAILIQ_DSN in your environment, run python 06-pipeline/sync.py twice. Check SELECT COUNT(*) FROM retailiq_demo.orders. To automate, schedule python run.py followed by the sync command on success using a local scheduler. No external schedule is enabled.

[All seven projects](../README.md) · Synthetic data · AI-assisted learning project
