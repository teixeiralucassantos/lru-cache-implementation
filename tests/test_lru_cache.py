import random

from lru_cache_implementation import LRUCache


class _ReferenceLRU:
    def __init__(self, capacity):
        self.capacity = capacity
        self.order = []
        self.data = {}

    def get(self, key):
        if key not in self.data:
            return -1
        self.order.remove(key)
        self.order.append(key)
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data[key] = value
            self.order.remove(key)
            self.order.append(key)
            return
        if len(self.data) >= self.capacity:
            lru_key = self.order.pop(0)
            del self.data[lru_key]
        self.data[key] = value
        self.order.append(key)


class TestLRUCache:
    def test_a_classic_eviction_sequence(self):
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        assert cache.get(1) == 1
        cache.put(3, 3)
        assert cache.get(2) == -1
        cache.put(4, 4)
        assert cache.get(1) == -1
        assert cache.get(3) == 3
        assert cache.get(4) == 4

    def test_getting_a_missing_key_returns_negative_one(self):
        cache = LRUCache(2)
        assert cache.get(99) == -1

    def test_updating_an_existing_key_refreshes_its_recency(self):
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        cache.put(1, 10)
        cache.put(3, 3)
        assert cache.get(2) == -1
        assert cache.get(1) == 10
        assert cache.get(3) == 3

    def test_a_capacity_of_one(self):
        cache = LRUCache(1)
        cache.put(1, 1)
        cache.put(2, 2)
        assert cache.get(1) == -1
        assert cache.get(2) == 2

    def test_getting_a_key_marks_it_most_recently_used(self):
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        cache.get(1)
        cache.put(3, 3)
        assert cache.get(2) == -1
        assert cache.get(1) == 1


class TestRandomStressAgainstReferenceImplementation:
    def test_many_random_operation_sequences_match_a_list_based_reference(self):
        """The core correctness property: the O(1) hash-map-plus-
        doubly-linked-list implementation must match an
        independent, straightforward (if O(n) per operation)
        reference that tracks recency with a plain list, across
        many random sequences of get/put operations and
        capacities."""
        rng = random.Random(1)
        for _ in range(50):
            capacity = rng.randint(1, 5)
            cache = LRUCache(capacity)
            reference = _ReferenceLRU(capacity)
            for _ in range(100):
                key = rng.randint(0, 7)
                if rng.random() < 0.5:
                    assert cache.get(key) == reference.get(key)
                else:
                    value = rng.randint(0, 100)
                    cache.put(key, value)
                    reference.put(key, value)
