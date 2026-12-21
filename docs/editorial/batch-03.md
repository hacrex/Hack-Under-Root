# Batch 03 · 2015 infrastructure labs

These ten articles are undated drafts. Each uses tools and features available by the end of 2015. No publication dates or Blogger IDs have been assigned.

| Article | Proposed photo and licence | Pixels and source year |
|---|---|---|
| [Why Docker sends your database export to build a one-page website](../../2015/docker_build_context.md) | [Victorgrigas](https://commons.wikimedia.org/wiki/File:Wikimedia_Foundation_Servers-8055_08.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | 4965 × 3309 · 2012 |
| [Docker can find your application until you add -v](../../2015/docker_bind_mount.md) | [Jemimus](https://commons.wikimedia.org/wiki/File:DHL_Netherlands_local_site_computer_room_server_racks_-_IMG_3297.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) | 3072 × 2304 · 2008 |
| [Stop a slow cron job from starting twice with flock](../../2015/flock_overlapping_cron.md) | [Ermell](https://commons.wikimedia.org/wiki/File:London_Big_Ben_Inner_Clock_Face_1070925-PSD.jpg) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | 2811 × 2720 · 2009 |
| [Why a Linux report opens for you but fails for your team](../../2015/umask_shared_reports.md) | [The National Archives (UK)](https://commons.wikimedia.org/wiki/File:A_view_of_the_server_room_at_The_National_Archives.jpg) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0) | 3600 × 2100 · 2011 |
| [Will the new office subnet overlap your VPN routes?](../../2015/check_overlapping_subnets.md) | [Esquilo](https://commons.wikimedia.org/wiki/File:PDC_server_room.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | 2400 × 1800 · 2010 |
| [Test a new web server before changing DNS with curl](../../2015/curl_virtual_host_cutover.md) | [User:Coolcaesar at en.wikipedia](https://commons.wikimedia.org/wiki/File:First_Web_Server.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | 2048 × 1536 · 2005 |
| [Why copying a qcow2 snapshot can leave your VM behind](../../2015/qcow2_backing_file.md) | [Christopher Bowns](https://commons.wikimedia.org/wiki/File:Virginia_Tech_-_data_center.jpg) · [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0) | 3264 × 2448 · 2008 |
| [A slow Linux VM and a quiet CPU — where did the time go?](../../2015/linux_vm_cpu_steal.md) | [Shawn O'Neil](https://commons.wikimedia.org/wiki/File:CGRB_server_room.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) | 4457 × 2095 · 2013 |
| [Why a five-minute EBS test can mislead you about a nightly import](../../2015/ebs_gp2_sustained_iops.md) | [Redline](https://commons.wikimedia.org/wiki/File:HP_EVA4400-1.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | 4026 × 3471 · 2014 |
| [Deploying behind ELB without cutting off active downloads](../../2015/elb_connection_draining.md) | [BalticServers.com](https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) | 2048 × 1360 · 2013 |

## What the examples established

Each article links to its source. Versioned manuals establish what the tools supported in 2015. The local checks used current Linux tools. The examples use fictional workloads, hostnames and networks.

| Exercise | Evidence and limits |
|---|---|
| Docker build and bind mount | Checked the Docker 1.9.1 manuals, shell syntax and creation of local inputs. Both articles identify the Docker steps as illustrative. A Docker daemon was unavailable. Verify the reported context size and listings on a development host. |
| Scheduled report | A separate lock attempt returned 75 while the descriptor was open, then ran and returned zero after release. No crontab changed. |
| File permissions | Observed directory and file pairs 700/600 and 750/640 in scratch directories. |
| VPN overlap | Python found the containing /22 and the contained /25. The alternative /24 returned no matches. |
| Web cutover | Two loopback requests returned HTTP 200 with different bodies, default site and shop build 42. No DNS records changed. |
| Disk migration | QEMU 10.0.13 listed two images before conversion and one afterwards. The guest-visible contents compared equal. Empty test disks do not establish guest bootability. |
| Guest CPU | Ran the five-second Linux sample and checked the illustrative ratio. No host diagnosis is implied. |
| EBS import | Python returned 300 baseline IOPS, 6,480,000 operations requested and 4,320,000 above baseline. This is a sizing model. |
| ELB | Checked the 40-second remainder against the 60-second deadline using AWS's deregistration rules. Both AWS examples are illustrative. No cloud resources were created. |

## Editorial pass

Tightened the Docker headline to match the actual experiment, separated theoretical budgets from observed outputs, and added checks that expose misleading success signals. The HTML preview at 360 pixels kept code inside scrolling blocks. Check the actual Blogger theme with the approved covers before release.

Each original JPEG has a digest, dimensions, creator, source page, licence and proposed alt text in [the candidate list](../../publishing/candidates.json). These server-room photos illustrate infrastructure and do not identify the machines behind any particular cloud service. Confirm framing, licensing, provenance and exact article revisions during human review.

The downloaded copies stay in ignored review folders under assets/images/2015. To reproduce a specific download from its pinned source, run the following command from the repository root with the project dependencies installed.

```bash
python scripts/image_pipeline.py 2015/qcow2_backing_file.md --pinned --download
```
