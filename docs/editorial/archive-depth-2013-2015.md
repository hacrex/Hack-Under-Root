# Descriptive writing review for 2013–2015

> This audit records the earlier inventory. See the [subsequent Blogger check and revision counts](batch-04.md) for the latest status.

## What readers found in the archive

Of the 67 files, 20 are confirmed drafts. The first versions usually demonstrated a command and stopped before explaining how to recognise a deceptive result. These two batches now walk through a diagnosis and show what changes the conclusion. No new articles count towards the 200-post target.

| Year | Protected published records | Unverified templates | Other unverified files | Drafts revised |
|---|---:|---:|---:|---:|
| 2013 | 8 | 0 | 2 | 0 |
| 2014 | 5 | 15 | 1 | 10 |
| 2015 | 0 | 15 | 1 | 10 |

Short archive records with a Blogger ID link to originals. Their local size does not establish the length of the live article. Leave those records, covers and posts intact. The 30 templates recycle the title as an introduction, overview and takeaway. Treat their category and date fields as unverified.

### 2013 editorial priorities

- **Kali Linux introduction.** The draft lists tools without giving readers a clear reason to choose the distribution. If its status clears, build the piece around a student choosing a live session or an isolated VM for a class. Explain which work survives a reboot and how to check it with a harmless text file. Verify the release's package list before claiming a tool ships by default.
- **Cloud security.** The current text names several service models in quick succession. If cleared, follow one fictional payroll export through a storage account, a hosted application and a self-managed server. Identify who grants access, who can recover a deleted copy and what a recovery rehearsal would prove.

## Revised drafts

The counts below exclude code blocks, tables, headings and standalone links. They describe the changes and do not set a minimum. Each draft retains its metadata, subject year and source links. No review approvals were issued.

| Article | Prose words before | After | New decision or diagnostic |
|---|---:|---:|---|
| [Which switch ports disappeared from the new inventory?](../../2014/comm_port_inventory.md) | 243 | 529 | Pick a stable comparison key and reconcile the totals. |
| [Deleted a Linux log but df still says the disk is full?](../../2014/deleted_log_disk_space.md) | 244 | 615 | Match device and inode before adding up worker handles. |
| [Did the backup arrive intact? Check it from the other disk](../../2014/file_checksum_copy.md) | 223 | 480 | Distinguish a path error from a failed integrity check. |
| [A hard link can quietly change yesterday’s backup](../../2014/hard_link_backup.md) | 231 | 516 | Read the inode and link counts before trusting a restore. |
| [How to sort IPv4 addresses without putting .100 before .9](../../2014/sort_ipv4_addresses.md) | 243 | 559 | Trace the first unequal field across two rooms. |
| [Why ls shows a 20 GiB virtual disk and du shows almost nothing](../../2014/sparse_vm_disk.md) | 270 | 618 | Compare equal bytes and different allocations, then budget for growth. |
| [How to split a server export without losing the last piece](../../2014/split_server_export.md) | 222 | 554 | Distinguish piece integrity from join order and plan suffix capacity. |
| [Why tail -f goes quiet after log rotation](../../2014/tail_log_rotation.md) | 248 | 548 | Identify which reader can see a late request at each handover. |
| [Why uniq -c counts the same switch port twice](../../2014/uniq_switch_events.md) | 265 | 517 | Separate duplicate reports, interruptions and elapsed time. |
| [Why wc -l gives 99 for a file with 100 records](../../2014/wc_missing_line.md) | 239 | 519 | Explain why two matching line totals can hide a lost record. |
| [Will the new office subnet overlap your VPN routes?](../../2015/check_overlapping_subnets.md) | 248 | 512 | Work out a /22 boundary and detect an ambiguous request. |
| [Test a new web server before changing DNS with curl](../../2015/curl_virtual_host_cutover.md) | 261 | 574 | Trace the selected destination and the site that actually responds. |
| [Docker can find your application until you add -v](../../2015/docker_bind_mount.md) | 273 | 535 | Distinguish hidden application files from missing permissions. |
| [Why Docker sends your database export to build a one-page website](../../2015/docker_build_context.md) | 275 | 572 | Trace a file sent to the daemon yet absent from the image. |
| [Why a five-minute EBS test can mislead you about a nightly import](../../2015/ebs_gp2_sustained_iops.md) | 310 | 593 | Compare import budgets across three processing windows. |
| [Deploying behind ELB without cutting off active downloads](../../2015/elb_connection_draining.md) | 292 | 572 | Separate idle, drain and worker timeouts and check surviving capacity. |
| [Stop a slow cron job from starting twice with flock](../../2015/flock_overlapping_cron.md) | 301 | 560 | Compare three job schedules and recognise stale report overwrites. |
| [A slow Linux VM and a quiet CPU — where did the time go?](../../2015/linux_vm_cpu_steal.md) | 269 | 532 | Interpret a five-second delta and separate competing causes. |
| [Why copying a qcow2 snapshot can leave your VM behind](../../2015/qcow2_backing_file.md) | 284 | 582 | Trace four reads and identify a blind spot in image comparison. |
| [Why a Linux report opens for you but fails for your team](../../2015/umask_shared_reports.md) | 297 | 565 | Explain two modes created under the same mask. |

## Checks and open questions

The articles retain their primary references. For original photo credits and version notes see [2014](batch-02.md) and [2015](batch-03.md). Tested the shell and Python exercises on current Linux and the disk example on QEMU 10.0.13. The two sparse copies compared equal despite different allocations. The repeated file creation test produced 640 for the existing file and 600 for the new one. Docker commands were checked against Docker 1.9.1 documentation without a daemon. AWS workloads and deployment timelines are hypothetical. Check the live theme and cover approvals separately.

## Held for publication history

Resolve each file against Blogger history before editing. Absence from a current public feed cannot rule out prior publication.

- [Introduction to Kali Linux: The Ethical Hacker's Swiss Army Knife](../../2013/introduction_to_kali_linux.md) · status unknown
- [The Rise of Cloud Computing: Early Security Concerns (2013)](../../2013/the_rise_of_cloud_computing_early_security_concerns.md) · status unknown
- [Customizing Arch Linux for Penetration Testing: A Hacker's Minimalist Toolkit](../../2014/customizing_arch_linux_for_penetration_testing_a_h.md) · template
- [Ethical Hacking Tools of 2014: A Comprehensive Overview](../../2014/ethical_hacking_tools_of_2014_a_comprehensive_over.md) · template
- [Exploring the Security Implications of Raspberry Pi in Home Automation](../../2014/exploring_the_security_implications_of_raspberry_p.md) · template
- [Heartbleed Explained: The OpenSSL Flaw and Its Impact on Online Security](../../2014/heartbleed_explained_the_openssl_flaw_and_its_impa.md) · template
- [Linux Kernel 3.15 Released: Key Features and What They Mean for Developers](../../2014/linux_kernel_3.15_released_key_features_and_what_t.md) · template
- [Network Function Virtualization (NFV): Revolutionizing Telecom and Enterprise Networking](../../2014/network_function_virtualization_(nfv)_revolutioniz.md) · template
- [OpenStack Icehouse to Juno: The Journey of Open Source Cloud Platforms](../../2014/openstack_icehouse_to_juno_the_journey_of_open_sou.md) · template
- [Parrot Security OS: A Fresh Take on Ethical Hacking and Privacy](../../2014/parrot_security_os_a_fresh_take_on_ethical_hacking.md) · template
- [Rise of Cyber Espionage: A Look at APT28 and State-Sponsored Hacking](../../2014/rise_of_cyber_espionage_a_look_at_apt28_and_state-.md) · template
- [Router OS vs. OpenWRT: Custom Firmware for Securing Networks](../../2014/router_os_vs._openwrt_custom_firmware_for_securing.md) · template
- [The End of BackTrack and the Rise of Kali Linux: What's Changed?](../../2014/the_end_of_backtrack_and_the_rise_of_kali_linux_wh.md) · template
- [The Rise of CoreOS: A Lightweight OS for the Container Era](../../2014/the_rise_of_coreos_a_lightweight_os_for_the_contai.md) · template
- [The Rise of Nation-State Hacking and APTs: A 2014 Perspective](../../2014/the_rise_of_nation_state_hacking_and_apts.md) · status unknown
- [The Role of Arduino in IoT Security: Strengths and Weaknesses](../../2014/the_role_of_arduino_in_iot_security_strengths_and_.md) · template
- [The Role of Encryption Post-Snowden Era: Protecting Data in a Surveillance World](../../2014/the_role_of_encryption_post-snowden_era_protecting.md) · template
- [The Shellshock Bug: How Bash Vulnerabilities Impacted the Internet](../../2014/the_shellshock_bug_how_bash_vulnerabilities_impact.md) · template
- [Arch Linux vs. Kali Linux: When Minimalism Meets Security Tools](../../2015/arch_linux_vs._kali_linux_when_minimalism_meets_se.md) · template
- [Cloud-First Operating Systems: Comparing ChromeOS and Cloud-Driven Workflows](../../2015/cloud-first_operating_systems_comparing_chromeos_a.md) · template
- [DevOps Meets Security: Introduction to DevSecOps Practices](../../2015/devops_meets_security_introduction_to_devsecops_pr.md) · template
- [IoT Tools Security: Common Threats and Countermeasures for Smart Homes](../../2015/iot_tools_security_common_threats_and_countermeasu.md) · template
- [Kali Linux 2.0 Release: Reimagining Penetration Testing Tools](../../2015/kali_linux_2.0_release_reimagining_penetration_tes.md) · template
- [Lenovo's Superfish Scandal: Understanding Man-in-the-Middle (MitM) Attacks](../../2015/lenovo's_superfish_scandal_understanding_man-in-th.md) · template
- [Linux Kernel 4.0: Live Patching and What It Means for System Stability](../../2015/linux_kernel_4.0_live_patching_and_what_it_means_f.md) · template
- [Linux Networking Stack Enhancements in Kernel 4.x Series](../../2015/linux_networking_stack_enhancements_in_kernel_4.x_.md) · template
- [OpenWRT for Hackers: Building a Secure, Customizable Router Firmware](../../2015/openwrt_for_hackers_building_a_secure,_customizabl.md) · template
- [Parrot OS vs. Kali Linux: Which One Fits Your Hacking Workflow?](../../2015/parrot_os_vs._kali_linux_which_one_fits_your_hacki.md) · template
- [Project Calico: A New Era in Cloud-Native Networking](../../2015/project_calico_a_new_era_in_cloud-native_networkin.md) · template
- [Ransomware Evolution: How Cryptowall 3.0 Dominated 2015](../../2015/ransomware_evolution_how_cryptowall_3.0_dominated_.md) · template
- [Raspberry Pi as a Pentesting Tool: From Kali Linux to Custom Scripts](../../2015/raspberry_pi_as_a_pentesting_tool_from_kali_linux_.md) · template
- [The Hacking Team Breach: A Turning Point in Surveillance Transparency (2015)](../../2015/the_hacking_team_breach_a_turning_point.md) · status unknown
- [The Role of Machine Learning in Modern Cybersecurity](../../2015/the_role_of_machine_learning_in_modern_cybersecuri.md) · template
- [Why HTTP/2 Is Changing the Web: Security and Speed Improvements](../../2015/why_http_2_is_changing_the_web_security_and_speed_.md) · template
