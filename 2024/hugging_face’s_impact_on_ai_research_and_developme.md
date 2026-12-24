---
id: hur-2024-huggingface-offline-bundle
status: draft
archive_year: 2024
category: Local AI
labels:
- Local AI
- Hugging Face
- Python
description: Test a local Transformers model with an empty cache and a clean runtime so missing tokenizer files show up before you travel.
---

# Your Hugging Face model works offline. Will it work on a second laptop?

The train has left the station, the demo laptop is offline and Transformers wants a tokenizer file. The same model loaded yesterday with Wi-Fi switched off. Yesterday's laptop had six months of cached downloads.

Test your delivery folder on a machine that has never seen the model. A disconnected development machine can still answer almost every file request from its cache.

## Pack the tokenizer with the weights

Use a small, licensed text classifier supported directly by your installed Transformers version. On the connected machine pin the model revision, then save both the model and tokenizer using their `save_pretrained` methods into one clean directory. Record the framework, Python and tokenizer dependencies separately.

Copy that directory into a clean lab environment with matching packages installed and networking disabled. This illustrative check assumes PyTorch and a compatible sequence classifier under `./ticket-model`.

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification

path = "./ticket-model"
tok = AutoTokenizer.from_pretrained(path, local_files_only=True)
model = AutoModelForSequenceClassification.from_pretrained(
    path, local_files_only=True
)
inputs = tok("Invoice missing", return_tensors="pt")
print(model(**inputs).logits.shape)
print(model.config.id2label)
```

For a three-class model expect one row with three scores. Check the label mapping too. An output shape can be correct while two queue names are reversed.

## Make the rehearsal fail once

Copy just the weights and configuration into a second directory. Point both loaders at that incomplete folder. The tokenizer should complain about missing vocabulary or configuration assets. If it works, inspect which files and paths the program actually used.

Keep a few harmless test phrases and their expected label names with the release. Compare the results on both machines before packing the laptop. If loading succeeds but inference runs out of memory, measure peak resident memory on the target. Having room for a download and having room to run it are two separate budgets.

[Transformers 4.42 model loading](https://huggingface.co/docs/transformers/v4.42.0/main_classes/model) · [Offline installation and cache](https://huggingface.co/docs/transformers/v4.42.0/installation)
