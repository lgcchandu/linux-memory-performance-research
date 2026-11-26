# Background and reading plan

This is a conceptual overview, not a completed systematic literature review.

Compute Express Link (CXL) is a cache-coherent interconnect family for host/device communication. CXL.io supports device discovery and conventional I/O, CXL.cache supports device caching of host memory, and CXL.mem supports host access to device-attached memory. Device capabilities vary. Memory expansion can increase capacity but may introduce different latency and bandwidth characteristics.

Tiered memory places data across memory resources with different performance or capacity. Policies may use access frequency, page migration and allocation placement. Potential trade-offs include migration overhead, contention, capacity, tail latency and application sensitivity. Linux NUMA provides a useful framework for studying locality, but ordinary NUMA experiments are not equivalent to CXL measurements.

Future experiments: compare local and remote memory placement, vary hot/cold working sets, measure migration overhead, and investigate database buffer pools and file-system page caches. Physical CXL experiments require appropriate hardware or a clearly documented simulation; neither was performed here.

## Primary reading starting points (not independently retrieved for this package)

- CXL Consortium specifications: https://computeexpresslink.org/
- Linux kernel CXL documentation: https://docs.kernel.org/driver-api/cxl/index.html
- Linux NUMA memory policy: https://docs.kernel.org/admin-guide/mm/numa_memory_policy.html
- STREAM benchmark: https://www.cs.virginia.edu/stream/
