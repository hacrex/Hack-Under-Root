# Batch 02 · 2014 Linux troubleshooting

Ten new undated drafts. The archive year describes the tools and subject matter. Publication and image approval remain pending.

| Article | Lab observation | Proposed photo and credit |
|---|---|---|
| [Why ls shows a 20 GiB virtual disk and du shows almost nothing](../../2014/sparse_vm_disk.md) | 256 MiB logical size, 4 KiB allocated after the write | [Evan-Amos](https://commons.wikimedia.org/wiki/File:35-Desktop-Hard-Drive.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 4560×3680 |
| [A hard link can quietly change yesterday’s backup](../../2014/hard_link_backup.md) | Monday retained 9000 after the rename | [Christian Jansky](https://commons.wikimedia.org/wiki/File:Western_Digital_WD2500BB_Hard_Disk_A.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 3872×2592 |
| [Deleted a Linux log but df still says the disk is full?](../../2014/deleted_log_disk_space.md) | The open descriptor returned still logging | [Evan-Amos](https://commons.wikimedia.org/wiki/File:Laptop-hard-drive-exposed.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 4600×3520 |
| [Did the backup arrive intact? Check it from the other disk](../../2014/file_checksum_copy.md) | Wrong path passed, destination failed, corrected copy passed | [Eric Gaba – Wikimedia Commons user Sting](https://commons.wikimedia.org/wiki/File:Seagate_ST33232A_hard_disk_inner_view.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 3016×1500 |
| [Why tail -f goes quiet after log rotation](../../2014/tail_log_rotation.md) | The two readers captured different requests | [Jemimus](https://commons.wikimedia.org/wiki/File:IBM_server_rack_internals_-_IBM_rack_server_serverroom_xseries_xseries_336_-_IMG_0556.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) · 3072×2304 |
| [How to split a server export without losing the last piece](../../2014/split_server_export.md) | Missing part detected, reassembled digest matched | [Victorgrigas](https://commons.wikimedia.org/wiki/File:Wikimedia_Foundation_Servers-8055_03.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 3456×5184 |
| [Why wc -l gives 99 for a file with 100 records](../../2014/wc_missing_line.md) | Three records restored | [Helpameout](https://commons.wikimedia.org/wiki/File:Wikimedia_Servers-0001_42.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 5475×3650 |
| [Why uniq -c counts the same switch port twice](../../2014/uniq_switch_events.md) | Five events in two runs | [ShakataGaNai](https://commons.wikimedia.org/wiki/File:Network_switches.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 3008×2000 |
| [Which switch ports disappeared from the new inventory?](../../2014/comm_port_inventory.md) | p3 removed and p8 added | [Simon A. Eugster](https://commons.wikimedia.org/wiki/File:Netgear_Gigabit_Switch_5-port.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) · 4928×3264 |
| [How to sort IPv4 addresses without putting .100 before .9](../../2014/sort_ipv4_addresses.md) | Desk order C, D, A, B | [Raysonho @ Open Grid Scheduler / Grid Engine](https://commons.wikimedia.org/wiki/File:AMDExtravaLANzaToronto9.jpg) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en) · 4928×3264 |

## Verification and review

Checked commands against the [GNU Coreutils 8.22 source manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi). Each article links to its relevant section. For the deleted log also see [unlink](https://man7.org/linux/man-pages/man2/unlink.2.html) and [lsof](https://github.com/lsof-org/lsof/blob/master/Lsof.8).

Ran the fenced examples under Bash on current Linux with fresh scratch directories. The data and scenarios are illustrative. No production servers, historical machines or live backups were involved. Filesystem allocation and log timing can vary. The operational suggestions outside code blocks still require testing on the reader's system.

Revised the examples to expose false positives, retained intentional failures and checked each rendered code block. Check mobile layout on Blogger before release. Verify photo credits, historical provenance, framing and suitability before approval. Some candidates also appear in older shortlists. Existing approvals do not carry over.

Downloaded original JPEGs into ignored yearwise pending folders. Recreate a folder from the pinned digest using the article path, for example

```bash
python scripts/image_pipeline.py 2014/file_checksum_copy.md --pinned --download
```
