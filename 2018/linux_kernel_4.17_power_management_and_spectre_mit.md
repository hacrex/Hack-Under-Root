---
id: hur-2018-linux-idle-spectre
status: draft
archive_year: 2018
category: Linux
labels:
- Linux
- Power management
- CPU
description: Read idle time and Spectre status on Linux 4.17. Use two quiet intervals to tell frequent wakeups from a change in CPU mitigation reporting.
---

# Linux 4.17 battery drain and Spectre status need different checks

A laptop runs for five hours after a kernel update. Yesterday it lasted six. The update also changed what Linux reports for Spectre. It's tempting to give that one visible change all the credit for the missing hour.

Start with an easier question to answer. When you leave the laptop alone, does the CPU get a chance to stay asleep?

## Read one idle state twice

On a Linux 4.17 machine exposing CPU idle statistics, list the state names for one logical CPU. Use the same state for both readings.

```bash
base=/sys/devices/system/cpu
grep . "$base"/cpu0/cpuidle/state*/name
state="$base/cpu0/cpuidle/state1"
cat "$state/usage" "$state/time"
sleep 60
cat "$state/usage" "$state/time"
```

Choose an existing directory if `state1` is absent. The driver reports entries and cumulative time in microseconds. Suppose usage increases by 600 and time by 30,000,000. That's 30 seconds in this state with an average of 50 milliseconds per entry.

A second interval with 6,000 entries and the same total gives five milliseconds per visit. Something is breaking the interval into shorter pieces. Look for periodic work, perhaps a panel applet refreshing a graph. Close that one applet and repeat. Check the other idle states too. A fall in one state's time could mean the processor spent longer in a deeper state.

## Keep a separate record of the security update

```bash
cat "$base"/vulnerabilities/spectre_v*
```

Save the output along with the kernel and firmware versions. The text describes what the running system reports about those vulnerabilities. A missing file leaves that check unanswered. Consult the distribution's update notice for the installed build.

Leave the protections enabled. No idle counter tells you how many watt-hours the screen used or how hard the wireless adapter worked. For a battery comparison, fix brightness, unplug accessories, use the same workload and compare energy lost over equal intervals.

If closing the applet changes the entry count but barely touches battery use, you have found a source of wakeups. You still have an hour to explain.

[CPU interfaces in Linux 4.17](https://raw.githubusercontent.com/torvalds/linux/v4.17/Documentation/ABI/testing/sysfs-devices-system-cpu) · [Ubuntu's Spectre update guidance](https://ubuntu.com/blog/ubuntu-updates-for-the-meltdown-spectre-vulnerabilities)
