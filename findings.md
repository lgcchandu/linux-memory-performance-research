# Pilot findings

54 observations were collected in an assistant-accessible Linux container (six sizes × three modes × three repetitions). See environment.json and measurements.csv for provenance. These are not measurements made by the repository owner.

| Working set | Sequential median ns/access | Random median ns/access | Logical read GB/s |
|---|---:|---:|---:|
| 16 KiB | 1.60 | 1.45 | 50.46 |
| 64 KiB | 1.55 | 3.38 | 51.73 |
| 256 KiB | 1.53 | 4.64 | 47.24 |
| 1 MiB | 1.65 | 9.06 | 44.13 |
| 4 MiB | 1.72 | 17.30 | 47.93 |
| 16 MiB | 1.66 | 86.61 | 46.69 |

Random dependent access became substantially slower as the working set grew, while sequential dependent access remained relatively stable. At 16 MiB, the random median was about 52 times the sequential median. This is consistent with locality and prefetch effects, but does not establish specific cache boundaries. Logical throughput remained between roughly 44 and 52 GB/s across median observations; it must not be interpreted as physical DRAM bandwidth.

Limitations: small sample size, shared container environment, no CPU pinning, no verified hardware counters, no controlled NUMA placement and no CXL device. Next steps: reproduce on a documented machine, increase trials, inspect cache topology, and test local versus remote NUMA allocation if available.
