# lru-cache-implementation

An LRU (least-recently-used) cache with O(1) `get` and `put`
operations, built entirely from scratch via a hash map combined
with a doubly linked list.

## Decisions worth knowing

- **Neither structure alone gives O(1) for everything needed**:
  a hash map alone gives O(1) lookup but no efficient way to track
  or update recency order; a plain linked list alone gives O(1)
  reordering but O(n) lookup by key. Combining them - the hash map
  storing a direct reference to each key's *node* in the linked
  list - gives O(1) for both.
- **The doubly linked list keeps entries ordered from least
  recently used (right after the `head` sentinel) to most
  recently used (right before the `tail` sentinel)** - both
  `get` and `put` move an accessed or inserted node to the most-
  recent end, and eviction always removes the node right after
  `head`, both O(1) pointer operations.
- **Two sentinel nodes (`head` and `tail`), holding no real key
  or value, eliminate special-casing "the list is empty" or "this
  is the first/last real node"** in every pointer operation - a
  node's removal and insertion logic is identical whether the
  list currently holds zero, one, or many real entries.
- **`get` on a missing key returns `-1` rather than raising**,
  matching the classic problem's own convention for this data
  structure.

## Usage

```python
from lru_cache_implementation import LRUCache

cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
cache.get(1)      # 1 (also marks 1 as most recently used)
cache.put(3, 3)   # evicts 2 (the least recently used)
cache.get(2)      # -1 (evicted)
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: an image-thumbnail-
cache scenario, a capacity-of-one case, a key-update-refreshes-
recency case, and 50 random sequences of get/put operations (100
operations each, across various capacities) matched against an
independent, deliberately simpler (if O(n) per operation)
reference implementation that tracks recency with a plain list.

- `test_many_random_operation_sequences_match_a_list_based_reference`
  is the strongest available correctness check - confirming the
  O(1) hash-map-plus-doubly-linked-list approach produces exactly
  the same get results and eviction decisions as the simpler
  reference, across many random operation sequences.

## Known limitations

- Not thread-safe; concurrent access from multiple threads would
  need external locking, since the pointer-surgery operations are
  not atomic.
- Capacity is fixed at construction and cannot be changed
  afterward; a caller wanting a resizable cache would need to
  build a new instance and re-insert entries.
