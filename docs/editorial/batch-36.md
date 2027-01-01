# Batch 36 · Ten new Local AI articles

These ten original drafts bring the collection to 40 of the planned 200 additions. They began in the 2026 subject-year folder. No publication dates have been assigned. The 287 earlier article files, including all 13 protected Blogger originals, are unchanged.

## Editorial review

The new pieces follow an application from input formatting to response delivery, storage, retrieval and evaluation. The earlier archive covers shared inference queues, document permissions, token accounting and model loading. These articles isolate different questions a reader can reproduce with a small fixture. Each draft links the technical sources it uses.

The following original Wikimedia Commons JPEGs were downloaded to the yearwise pending directories and their SHA-256 digests checked against the shortlist. All ten are distinct from earlier candidates. The offline reader includes the originals and full credits. The images illustrate the subjects. They do not depict the specific tests or endorse the tools. Check provenance, subject fit, licence and attribution before approval.

| Draft | Image credit | Licence | Pixels |
|---|---|---|---|
| [Why your local chat model starts writing both sides of the conversation](../../2026/local_chat_template_tokens.md) | [daudi_mukiibi](https://commons.wikimedia.org/wiki/File:Software_developer_at_work_01.jpg) · 2017-11-06 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | 4608 × 3456 |
| [An Ollama answer stops halfway. Did the model finish or did the stream break?](../../2026/ollama_ndjson_stream_reader.md) | [Shixart1985](https://commons.wikimedia.org/wiki/File:Macbook_retina_keyboard_closeup.jpg) · 2021-03-10 | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) | 4787 × 3196 |
| [Why an AI answer arrives all at once behind NGINX](../../2026/nginx_streaming_ai_responses.md) | [Jemimus](https://commons.wikimedia.org/wiki/File:IBM_server_behind_cabling_-_IMG_3357.jpg) · 2008-04-21 | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) | 3072 × 2304 |
| [How 662 tokens took 2,040 slots in an embedding batch](../../2026/embedding_batch_padding.md) | [Chi Ho Chan from Hong Kong](https://commons.wikimedia.org/wiki/File:Gigabyte_GTX_1660_Ti_graphics_card_%2851993493927%29.jpg) · 2022-04-11 | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) | 5704 × 3803 |
| [Why a copied Hugging Face model works on one laptop and fails offline](../../2026/hugging_face_offline_snapshot.md) | [user:健ちゃん](https://commons.wikimedia.org/wiki/File:PC_Mass_storage_device_USB_flash_drives.jpg) · 2008-11-08 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | 3264 × 2448 |
| [Why the SQLite WAL grows while you scroll through old AI chats](../../2026/sqlite_wal_chat_history.md) | [Mk2010](https://commons.wikimedia.org/wiki/File:Hard_disk_drive_platter,_Western_Digital_Caviar_250Gb_WD2500AAKS.jpg) · 2024-02-05 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) | 2975 × 1983 |
| [Ollama returned an embedding. Did it read the last page?](../../2026/ollama_embedding_truncation.md) | [TaBaZzz](https://commons.wikimedia.org/wiki/File:Elef_Milim_IETV_Archive_20180423_14.jpg) · 2018-04-23 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | 4608 × 3456 |
| [SQLite found ERR 42 when you searched for ERR-42. Is that a bug?](../../2026/sqlite_fts5_error_codes.md) | [Fletcher](https://commons.wikimedia.org/wiki/File:Macbook_Pro_Keyboard_%28US_Layout%29.jpg) · 2019-01-27 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) | 4032 × 3024 |
| [Why two Kubernetes Pods use different versions of the same AI prompt](../../2026/kubernetes_prompt_configmap.md) | [Photo taken 2005 by David Monniaux (just cropped a bit by Bdk)](https://commons.wikimedia.org/wiki/File:Wikimedia_Paris_servers.jpg) · 2005-03-28 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | 2184 × 1572 |
| [Did your AI ticket router recognise the problem or the customer?](../../2026/support_ticket_group_split.md) | [Panelxf](https://commons.wikimedia.org/wiki/File:Telephone_Headset.jpg) · 1990s | [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en) | 3072 × 2048 |

## Evidence and limitations

- **Chat templates.** Transformers 4.57.1 and Jinja2 3.1.6 with a synthetic word-level tokenizer produced four IDs without the assistant cue and five with it. Both tokenisation paths agreed. No model weights were used.
- **Ollama streaming.** The in-memory reader handled a final fragment, a missing completion event, an error record and malformed JSON. The transport examples use simulated responses.
- **NGINX.** A disposable loopback server sent three one-second ticks. Direct curl timings were 0.02, 1.02 and 2.02 seconds. With NGINX 1.28.3 and buffering on, all arrived at 3.01 seconds. With buffering off they arrived at 0.01, 1.02 and 2.02 seconds. These are local observations for small writes.
- **Padding.** Python counted 662 useful positions. The original, sorted and separately batched inputs used 2,040, 2,024 and 704 slots. No throughput improvement was measured.
- **Offline snapshots.** A temporary directory with broken, external and valid links flagged only the first two. The download call uses placeholders. No model download or offline inference was attempted.
- **SQLite.** The passive checkpoint returned (0, 10, 2) with an active reader and (0, 10, 10) after it committed. The FTS5 phrase matched two codes. Equality matched one. Both exercises ran on SQLite 3.55.0.
- **Embedding truncation.** Both request bodies parsed with truncation disabled. The long fixture retained its last sentence. Confirm the active context and response on the intended Ollama installation.
- **ConfigMaps.** Read-only example commands passed shell syntax checks. The scenario is hypothetical. No cluster changes or live probes were made.
- **Evaluation.** GroupKFold produced disjoint customer sets in both folds. The accuracy figures illustrate the question and are separate from the split test.

## Publication holds

The reader loaded ten JPEGs and fifteen code blocks at 320, 360 and 820 pixels with no broken internal anchors or horizontal overflow. All 44 repository tests passed. The editorial gate rejected all ten unreviewed revisions. The Blogger dry run selected zero of 297 articles. Verify dates, exact text and photos before release. No approval, publication or test-draft permission has been granted.
