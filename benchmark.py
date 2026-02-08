"""
benchmark.py
Empirical comparison required by assignment:

Quicksort:
- Randomized vs deterministic (first pivot)
- Datasets: random, sorted, reverse-sorted, repeated
- Metrics: execution time + peak memory (tracemalloc)

Hashing:
- Insert/search/delete times
- Reports final load factor and capacity

"""

from __future__ import annotations
import time
import json
import random
import tracemalloc
from typing import Dict, Any, List, Callable, Tuple

from quicksort import randomized_quicksort_inplace, deterministic_quicksort_inplace, is_sorted
from hashing import HashTableChaining


def _measure_time_and_memory(fn: Callable[[], None]) -> Tuple[float, int]:
    tracemalloc.start()
    start = time.perf_counter()
    fn()
    elapsed = time.perf_counter() - start
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return elapsed, peak


def _make_datasets(n: int, rng: random.Random) -> Dict[str, List[int]]:
    rand_arr = [rng.randint(0, n) for _ in range(n)]
    sorted_arr = list(range(n))
    reverse_arr = list(range(n, 0, -1))
    repeated_arr = [42] * n
    return {
        "random": rand_arr,
        "sorted": sorted_arr,
        "reverse_sorted": reverse_arr,
        "repeated": repeated_arr,
    }


def benchmark_quicksort(sizes: List[int], seed: int = 123, trials: int = 3) -> Dict[str, Any]:
    rng = random.Random(seed)
    results: Dict[str, Any] = {"trials": trials, "sizes": {}}

    for n in sizes:
        datasets = _make_datasets(n, rng)
        results["sizes"][str(n)] = {}

        for ds_name, arr in datasets.items():
            r_times, r_mems = [], []
            d_times, d_mems = [], []

            for t in range(trials):
                # randomized
                data_r = list(arr)

                def run_r():
                    randomized_quicksort_inplace(data_r, seed=seed + t)

                sec, peak = _measure_time_and_memory(run_r)
                assert is_sorted(data_r)
                r_times.append(sec)
                r_mems.append(peak)

                # deterministic
                data_d = list(arr)

                def run_d():
                    deterministic_quicksort_inplace(data_d)

                sec, peak = _measure_time_and_memory(run_d)
                assert is_sorted(data_d)
                d_times.append(sec)
                d_mems.append(peak)

            results["sizes"][str(n)][ds_name] = {
                "randomized": {
                    "time_sec_avg": sum(r_times) / trials,
                    "time_sec_trials": r_times,
                    "peak_mem_bytes_avg": int(sum(r_mems) / trials),
                    "peak_mem_bytes_trials": r_mems,
                },
                "deterministic_first_pivot": {
                    "time_sec_avg": sum(d_times) / trials,
                    "time_sec_trials": d_times,
                    "peak_mem_bytes_avg": int(sum(d_mems) / trials),
                    "peak_mem_bytes_trials": d_mems,
                },
            }

    return results


def benchmark_hashing(n: int = 50_000, seed: int = 123) -> Dict[str, Any]:
    rng = random.Random(seed)
    keys = [rng.randint(0, 10**9) for _ in range(n)]
    ht = HashTableChaining(initial_capacity=11, seed=seed, max_alpha=0.75)

    def do_insert():
        for k in keys:
            ht.insert(k, k + 1)

    insert_sec, insert_peak = _measure_time_and_memory(do_insert)

    # sample queries (~ up to 10k)
    sample = keys[:: max(1, n // 10_000)]
    miss = [k + 1_000_000_007 for k in sample]

    def do_search_success():
        for k in sample:
            _ = ht.search(k)

    s_sec, s_peak = _measure_time_and_memory(do_search_success)

    def do_search_fail():
        for k in miss:
            _ = ht.search(k)

    f_sec, f_peak = _measure_time_and_memory(do_search_fail)

    def do_delete():
        for k in sample:
            ht.delete(k)

    d_sec, d_peak = _measure_time_and_memory(do_delete)

    return {
        "n_inserted": n,
        "final_capacity": ht.capacity,
        "final_load_factor": ht.load_factor,
        "insert": {"time_sec": insert_sec, "peak_mem_bytes": insert_peak},
        "search_success": {"time_sec": s_sec, "peak_mem_bytes": s_peak, "queries": len(sample)},
        "search_fail": {"time_sec": f_sec, "peak_mem_bytes": f_peak, "queries": len(sample)},
        "delete": {"time_sec": d_sec, "peak_mem_bytes": d_peak, "deletes": len(sample)},
    }


def _print_quicksort_table(qres: Dict[str, Any]) -> None:
    print("\n=== QUICKSORT RESULTS (avg over trials) ===")
    header = (
        "size | dataset        | rand_time(s) | det_time(s)  | rand_peak(B) | det_peak(B)"
    )
    print(header)
    print("-" * len(header))

    for n_str, per_ds in qres["sizes"].items():
        for ds_name, algs in per_ds.items():
            r = algs["randomized"]
            d = algs["deterministic_first_pivot"]
            print(
                f"{n_str:>4} | {ds_name:<13} | "
                f"{r['time_sec_avg']:<11.6f} | {d['time_sec_avg']:<11.6f} | "
                f"{r['peak_mem_bytes_avg']:<11} | {d['peak_mem_bytes_avg']}"
            )


def main():
    sizes = [1000, 5000, 10000, 20000]
    trials = 3

    qres = benchmark_quicksort(sizes=sizes, seed=123, trials=trials)
    hres = benchmark_hashing(n=50_000, seed=123)

    # Save results for your report tables/graphs
    out = {"quicksort": qres, "hashing": hres}
    with open("results.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    _print_quicksort_table(qres)

    print("\n=== HASHING RESULTS ===")
    print(json.dumps(hres, indent=2))

    print("\nSaved: results.json")


if __name__ == "__main__":
    main()
