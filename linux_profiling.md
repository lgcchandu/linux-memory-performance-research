# Optional profiling on your machine

After compiling via the runner, inspect topology with `lscpu`, `free -h`, and `cat /proc/meminfo`. Install `numactl` if needed and run `numactl --hardware`. Only compare nodes if multiple usable nodes exist; document CPU and memory bindings.

Example: `perf stat -e cycles,instructions,cache-misses,page-faults ./build/memory 16384 random 1000`. This measures the whole process including initialization, unlike the internal timer. Permissions, WSL and virtualization may prevent counter access. Do not substitute invented counters. `vmstat 1` can show system-wide activity but is not process-specific.

If two nodes exist and bindings are permitted, compare `numactl --cpunodebind=0 --membind=0 ./build/memory 16384 random 1000` against the same command with `--membind=1`. Record topology, repeat trials and avoid interpreting this as CXL hardware.
