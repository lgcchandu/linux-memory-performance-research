# Methodology

The latency benchmark builds a single cyclic permutation of 32-bit indices. Sequential mode follows adjacent indices; random mode follows a shuffled cycle. Both use dependent loads, preventing independent accesses from hiding latency. Initialization and one warm-up traversal occur outside the timed region. The final index is printed to retain the computation. Each timed traversal executes at least four million accesses and at least two full cycles.

The throughput benchmark repeatedly sums a contiguous array of 64-bit integers. A compiler barrier between passes prevents hoisting repeated scans. Reported GB/s is logical bytes read divided by elapsed seconds, not measured DRAM traffic. Cache reuse and vectorization can affect this metric.

The pilot uses six sizes (16 KiB to 16 MiB), three repetitions per mode, randomized execution order, GCC -O3 and C++17. Random seeds are 1000 through 1002. The independent variables are size and access pattern; outcomes are nanoseconds per dependent access or logical GB/s. Report medians, means, sample standard deviations and ranges. No statistical significance claims are made from three repetitions.

Controls: fixed compiler flags, identical data structure for both latency modes, warm-up, deterministic seeds, separate processes. Remaining confounders include scheduling, frequency scaling, shared caches, virtualization, page placement, prefetching and timer overhead. Cache sizes cannot be inferred definitively from timing alone. For a stronger study, pin CPU affinity, record topology and frequency policy, use more repetitions, and repeat on bare metal.
