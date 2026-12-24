---
id: hur-2022-model-card-splits
status: draft
archive_year: 2022
category: AI
labels:
- AI
- Hugging Face
- Datasets
description: Audit a speech classifier's evaluation split with a few lines of Python before relying on its published accuracy.
---

# A model card says 96% accuracy. Has the model heard this speaker before?

A speech classifier will route calls from customers you've never heard. Its model card reports 96% accuracy on held-out clips. Before downloading the weights, find out what the authors held out.

A single caller might contribute fifty recordings. Put forty into training and ten into evaluation and you have ten new clips of a familiar voice. The model may pick up the microphone, room noise or pronunciation. That can be useful for a personal voice assistant. It makes a poor test of a public helpline.

## Check the split without opening the audio

Look for a linked dataset, revision and split names in the Hugging Face model card. If the dataset supplies stable anonymous speaker IDs, you can run a quick check on those columns alone. Here are invented IDs in the same shape.

```python
train_ids = ["s1", "s1", "s2", "s3"]
test_ids = ["s3", "s4", "s3", "s5"]
known = set(train_ids)
print(len(known.intersection(test_ids)))
print(sum(s in known for s in test_ids), len(test_ids))
```

One speaker crosses the boundary. Two of the four test clips belong to that speaker. Counting unique people alone hides how much a frequent caller contributes to the final score.

## What would change the buying decision?

Ask for accuracy on unseen speakers, with the number of speakers and recordings beside it. If the score drops, check whether the new group also uses a different language or telephone codec. Separating speakers may have separated recording conditions too.

If IDs restart at zero in each recording session, a matching number proves little. Ask how identities were assigned before filing a leakage report. When the dataset has no reliable identifier, record that limitation and reserve a small, consented set of new voices for the actual routing test. A missing field in the card is a good question for the maintainer.

[Writing model cards](https://huggingface.co/blog/model-cards) · [Datasets 2.2.1 reference](https://huggingface.co/docs/datasets/v2.2.1/package_reference/main_classes)
