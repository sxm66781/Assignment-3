"""
hashing.py
Hash Table with Chaining (separate chaining)

Requirements satisfied:
- Chaining for collisions
- Universal hash family: h_{a,b}(k) = ((a*k + b) mod p) mod m
- insert/search/delete
- Dynamic resizing to keep load factor low
- Prints a small demo output when run directly
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Optional, Iterator, Tuple, List
import random


def _next_prime(n: int) -> int:
    """Simple prime finder (sufficient for assignment-scale sizes)."""
    def is_prime(x: int) -> bool:
        if x < 2:
            return False
        if x % 2 == 0:
            return x == 2
        r = int(x ** 0.5)
        for d in range(3, r + 1, 2):
            if x % d == 0:
                return False
        return True

    x = max(2, n)
    while not is_prime(x):
        x += 1
    return x


@dataclass
class _Entry:
    key: Any
    value: Any


class HashTableChaining:
    def __init__(self, initial_capacity: int = 11, seed: Optional[int] = 42, max_alpha: float = 0.75):
        self._m = _next_prime(initial_capacity)
        self._table: List[List[_Entry]] = [[] for _ in range(self._m)]
        self._n = 0
        self._max_alpha = max_alpha

        self._rng = random.Random(seed)
        self._p = 2_147_483_647  # 2^31 - 1 (prime)
        self._a = self._rng.randrange(1, self._p)
        self._b = self._rng.randrange(0, self._p)

    @property
    def size(self) -> int:
        return self._n

    @property
    def capacity(self) -> int:
        return self._m

    @property
    def load_factor(self) -> float:
        return self._n / self._m

    def _key_to_int(self, key: Any) -> int:
        if isinstance(key, int):
            k = key
        else:
            k = hash(key)
        return (k % self._p + self._p) % self._p

    def _hash(self, key: Any) -> int:
        k = self._key_to_int(key)
        return ((self._a * k + self._b) % self._p) % self._m

    def _resize(self, new_capacity: int) -> None:
        new_m = _next_prime(new_capacity)
        old_items = list(self.items())

        self._m = new_m
        self._table = [[] for _ in range(self._m)]
        self._n = 0

        # New universal hash parameters for the new table size
        self._a = self._rng.randrange(1, self._p)
        self._b = self._rng.randrange(0, self._p)

        for k, v in old_items:
            self.insert(k, v)

    def insert(self, key: Any, value: Any) -> None:
        idx = self._hash(key)
        chain = self._table[idx]

        for entry in chain:
            if entry.key == key:
                entry.value = value
                return

        chain.append(_Entry(key, value))
        self._n += 1

        if self.load_factor > self._max_alpha:
            self._resize(self._m * 2)

    def search(self, key: Any) -> Optional[Any]:
        idx = self._hash(key)
        for entry in self._table[idx]:
            if entry.key == key:
                return entry.value
        return None

    def delete(self, key: Any) -> bool:
        idx = self._hash(key)
        chain = self._table[idx]
        for i, entry in enumerate(chain):
            if entry.key == key:
                chain.pop(i)
                self._n -= 1
                return True
        return False

    def items(self) -> Iterator[Tuple[Any, Any]]:
        for chain in self._table:
            for entry in chain:
                yield entry.key, entry.value


if __name__ == "__main__":
    print("=== HASH TABLE OUTPUT TEST ===")
    ht = HashTableChaining(initial_capacity=5, seed=7, max_alpha=0.75)

    ht.insert("apple", 10)
    ht.insert("banana", 20)
    ht.insert("orange", 30)
    print("Size:", ht.size, "Capacity:", ht.capacity, "Load factor:", round(ht.load_factor, 3))

    print("Search apple ->", ht.search("apple"))
    print("Search grape ->", ht.search("grape"))

    print("Delete banana ->", ht.delete("banana"))
    print("Search banana ->", ht.search("banana"))
    print("Final Size:", ht.size, "Capacity:", ht.capacity, "Load factor:", round(ht.load_factor, 3))
