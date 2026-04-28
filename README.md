# osu-reframe-suite

This repository contains a small [ReFrame](https://reframe-hpc.readthedocs.io/) suite for building and running [osu-micro-benchmarks](https://mvapich.cse.ohio-state.edu/benchmarks/) on HPC systems. The suite focuses on three benchmark families:

- point-to-point (`pt2pt`)
- one-sided (`one-sided`)
- collective (`collective`)

Each family is parameterized over a fixed set of message sizes and runs multiple OSU benchmark executables to measure latency or bandwidth.

## What The Suite Measures

| Family | Benchmark |
| --- | --- |
| Point-to-point | `osu_latency`, `osu_bw`, `osu_bibw`, `osu_latency_mp` |
| One-sided | `osu_put_bw`, `osu_put_bibw`, `osu_get_bw`, `osu_get_latency`, `osu_put_latency` |
| Collective | `osu_allreduce`, `osu_iallreduce`, `osu_bcast`, `osu_alltoall`, `osu_allgather`, `osu_gather` |

## Message Sizes

The test classes use the following message sizes, as defined in the benchmark scripts.

| Message size (bytes) |
| --- |
| 8 |
| 8192 |
| 1048598 |
| 1073741824 |


## File Layout

| File | Purpose |
| --- | --- |
| `osu_build_class.py` | Downloads and builds `osu-micro-benchmarks` |
| `run_osu_pt2pt.py` | ReFrame tests for point-to-point benchmarks |
| `run_osu_onesided.py` | ReFrame tests for one-sided benchmarks |
| `run_osu_collective.py` | ReFrame tests for collective benchmarks |
| `sysconfig.yaml` | Site or system configuration for ReFrame |

