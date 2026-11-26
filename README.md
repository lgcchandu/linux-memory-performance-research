
# Linux Memory Performance Research

## Overview

This project investigates memory performance in Linux environments
through reproducible experiments using C++, Python, and statistical
analysis.

The research focuses on understanding how memory access patterns,
working-set sizes, CPU cache behavior, and memory locality influence
application performance.

The project also explores the implications of emerging memory
technologies, including Compute Express Link (CXL) and tiered memory,
for modern cloud computing infrastructure.

## Research Objectives

- Evaluate sequential and random memory access performance.
- Measure memory bandwidth and access latency.
- Investigate the impact of working-set size on CPU cache behavior.
- Analyze Linux memory management and page faults.
- Explore NUMA-aware memory allocation where hardware permits.
- Study emerging memory architectures, including CXL and tiered memory.
- Develop a reproducible benchmarking and analysis framework.

## Research Questions

1. How do sequential and random memory access patterns affect throughput?
2. How does working-set size influence memory access latency?
3. How does memory locality affect application performance?
4. What trade-offs arise when introducing multiple memory tiers?

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | C++, Python |
| Operating System | Linux |
| Benchmarking | C++ chrono, Linux perf |
| System Analysis | vmstat, numactl, procfs |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib |
| Version Control | Git, GitHub |

## Planned Repository Structure

```text
linux-memory-performance-research/
├── benchmarks/
├── scripts/
├── results/
├── plots/
├── research/
├── README.md
├── requirements.txt
└── LICENSE
```

## Experimental Methodology

1. Document hardware and operating system configurations.
2. Implement controlled memory-access benchmarks.
3. Execute experiments across multiple working-set sizes.
4. Repeat measurements to account for variability.
5. Collect and analyze performance metrics.
6. Visualize findings and document limitations.

## Expected Metrics

- Memory access latency (ns)
- Memory bandwidth (GB/s)
- Execution time
- Page faults
- Cache misses, where measurable
- Statistical variability across repeated trials

## Research Limitations

Initial experiments use conventional memory hardware. CXL and tiered
memory are initially investigated through literature review rather
than direct hardware experimentation.

NUMA and hardware performance-counter experiments depend on
the capabilities of the available computing environment.

## Project Status

Work in Progress

## Author

Lohit Golli

PhD Student in Technology & Artificial Intelligence
Southwest Baptist University

M.S. in Computer Science
Northern Arizona University

## License

MIT License
