# Hugging Face Datasets Search Integration

Hugging Face allows direct search and retrieval over parquet/jsonl files via the `datasets` library.

```python
from datasets import load_dataset

# Load dataset from Hugging Face
dataset = load_dataset("advafzal/bangladesh-civil-litigation-dataset", "legislation")

# Filter records
results = dataset["train"].filter(lambda row: "injunction" in row["marginal_note"].lower())
print(f"Found {len(results)} matching records")
```
