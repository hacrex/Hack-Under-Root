# Linux cgroups v2: Managing Resource Pressure

**Date:** 2025 (archive year; exact publication date not assigned)
**Category:** Linux & OS
**Status:** Draft — newly written archive contribution

---

## Introduction

A process can be healthy while its neighbors consume all available memory or CPU. cgroups v2 provides a unified hierarchy for controlling resource consumption.

## Architecture and setup

Inspect the service's cgroup using systemd and read memory.current, memory.events and cpu.stat. Compare throttling and reclaim with application latency. Pressure stall information distinguishes time spent waiting for resources from simple utilization.

## Practical implementation

Set MemoryHigh to encourage reclaim before a hard MemoryMax limit. Use CPUWeight for relative allocation and reserve hard quotas for workloads that need them. Test changes with realistic traffic; an overly restrictive limit can cause cascading retries.

## Operational considerations

Track OOM events, throttled time and pressure before and after tuning. Do not assume that adding a limit increases available capacity.

## Further reading

- https://docs.kernel.org/admin-guide/cgroup-v2.html
