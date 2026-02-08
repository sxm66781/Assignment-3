Randomized Quicksort

In-place sorting algorithm.

Pivot selected uniformly at random from the subarray.

Uses three-way partitioning to handle duplicate elements efficiently.

Avoids consistently unbalanced partitions.

Expected running time grows proportional to n log n.

Deterministic Quicksort

In-place sorting algorithm.

Pivot always chosen as the first element.

Uses the same three-way partitioning method.

Performs well on random input.

Degrades to quadratic time on sorted and reverse-sorted arrays.

Hash Table with Chaining

Uses separate chaining to resolve collisions.

Each bucket stores a list of key-value pairs.

Universal hash function used for better key distribution.

Supports insert, search, and delete operations.

Dynamic resizing keeps the load factor low.

Benchmarking

Compares randomized and deterministic quicksort.

Tested on random, sorted, reverse-sorted, and repeated-element arrays.

Measures execution time and peak memory usage.

Benchmarks hash table insert, search, and delete operations.

Saves all benchmark results to results.json.

How to Run the Code

Ensure Python 3.10 or later is installed.

Open a terminal and navigate to the project directory.

Run the benchmarking script:

python benchmark.py

The script will:

Execute all sorting and hashing experiments.

Print performance results to the console.

Generate a results.json file with all benchmark data.