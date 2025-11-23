"""
benchmark_optimized.py

Deliverable 3: Optimization, Scaling, and Final Evaluation.

- Generates datasets of various sizes and distributions
- Benchmarks Merge Sort and Randomized Quick Sort
- Records average time + peak memory to CSV
- Produces time and memory graphs for the report
"""

import csv
import os
import random
import time
import tracemalloc
from collections import defaultdict
from typing import Sequence, List, Dict, Any

from merge_sort_module import merge_sort
from randomized_quicksort_module import randomized_quick_sort


def generate_dataset(n: int, distribution: str, seed: int | None = None) -> List[int]:
    rng = random.Random(seed)
    data = [rng.randint(0, n * 10) for _ in range(n)]

    if distribution == "sorted":
        data.sort()
    elif distribution == "reversed":
        data.sort(reverse=True)
    elif distribution == "partial":
        data.sort()
        # shuffle 10% of the elements to create "almost sorted"
        k = max(1, n // 10)
        for _ in range(k):
            i = rng.randrange(n)
            j = rng.randrange(n)
            data[i], data[j] = data[j], data[i]
    # "random" stays as generated
    return data


def run_single(algorithm, data: Sequence[int]) -> tuple[float, float]:
    """
    Run one algorithm on one dataset.

    Returns:
        (elapsed_time_seconds, peak_memory_megabytes)
    """
    tracemalloc.start()
    start = time.perf_counter()
    result = algorithm(data)
    elapsed = time.perf_counter() - start
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # correctness check
    assert list(result) == sorted(data), "Output is not correctly sorted."

    peak_mb = peak / (1024 * 1024)
    return elapsed, peak_mb


def write_csv(rows: List[Dict[str, Any]], csv_path: str) -> None:
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "n",
                "distribution",
                "algorithm",
                "avg_time_s",
                "avg_mem_mb",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)


def make_plots(csv_path: str, out_dir: str = "results") -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print(
            "matplotlib is not installed. "
            "Run 'pip install --user matplotlib' if you want graphs."
        )
        return

    rows = []
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["n"] = int(row["n"])
            row["avg_time_s"] = float(row["avg_time_s"])
            row["avg_mem_mb"] = float(row["avg_mem_mb"])
            rows.append(row)

    # For graphs, keep only random distribution (cleaner story)
    random_rows = [r for r in rows if r["distribution"] == "random"]
    by_algo = defaultdict(list)
    for r in random_rows:
        by_algo[r["algorithm"]].append(
            (r["n"], r["avg_time_s"], r["avg_mem_mb"])
        )

    # Time graph
    plt.figure()
    for algo, pts in by_algo.items():
        pts.sort()
        ns = [p[0] for p in pts]
        times = [p[1] for p in pts]
        plt.plot(ns, times, marker="o", label=algo)
    plt.xlabel("Input size n")
    plt.ylabel("Average time (s)")
    plt.title("Sorting time vs n (random distribution)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "times.png"))

    # Memory graph
    plt.figure()
    for algo, pts in by_algo.items():
        pts.sort()
        ns = [p[0] for p in pts]
        mems = [p[2] for p in pts]
        plt.plot(ns, mems, marker="o", label=algo)
    plt.xlabel("Input size n")
    plt.ylabel("Average peak memory (MB)")
    plt.title("Peak memory vs n (random distribution)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "memory.png"))

    print(f"Saved graphs to {out_dir}/times.png and {out_dir}/memory.png")


def main() -> None:
    sizes = [50_000, 100_000, 150_000, 200_000, 300_000]
    distributions = ["random", "sorted", "reversed", "partial"]
    runs = 3

    os.makedirs("results", exist_ok=True)
    rows: List[Dict[str, Any]] = []

    print("Starting Deliverable 3 benchmark...")
    for n in sizes:
        for dist in distributions:
            for algo_name, algo_fn in [
                ("merge_sort", merge_sort),
                ("randomized_quick_sort", randomized_quick_sort),
            ]:
                times: List[float] = []
                mems: List[float] = []
                for r in range(runs):
                    data = generate_dataset(n, dist, seed=r)
                    t, m = run_single(algo_fn, data)
                    times.append(t)
                    mems.append(m)
                avg_time = sum(times) / len(times)
                avg_mem = sum(mems) / len(mems)
                rows.append(
                    {
                        "n": n,
                        "distribution": dist,
                        "algorithm": algo_name,
                        "avg_time_s": avg_time,
                        "avg_mem_mb": avg_mem,
                    }
                )
                print(
                    f"n={n:6d} dist={dist:8s} algo={algo_name:20s} "
                    f"time={avg_time:.4f}s mem={avg_mem:.2f} MB"
                )

    csv_path = os.path.join("results", "raw_results.csv")
    write_csv(rows, csv_path)
    print(f"\nWrote CSV results to {csv_path}")

    make_plots(csv_path)


if __name__ == "__main__":
    main()
