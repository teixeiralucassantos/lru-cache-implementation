"""An LRU (least-recently-used) cache with O(1) `get` and `put`
operations, built from scratch via a hash map combined with a
doubly linked list - the hash map gives O(1) lookup by key, and
the doubly linked list gives O(1) reordering and eviction, which
neither structure alone could provide together."""

from __future__ import annotations

__all__ = ["LRUCache"]


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: int | None = None, value: int | None = None) -> None:
        self.key = key
        self.value = value
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    """A fixed-capacity cache that evicts the least-recently-used
    entry when it is full and a new key needs to be inserted.

    A doubly linked list keeps every entry ordered from least
    recently used (right after the `head` sentinel) to most
    recently used (right before the `tail` sentinel). A hash map
    from key to that key's list node gives O(1) lookup, so a
    `get` or `put` never needs to scan the list to find an
    existing entry - it only needs O(1) pointer surgery to move a
    node once it is already found, and O(1) pointer surgery to
    remove the least-recently-used node (always the one right
    after `head`) on eviction. Two sentinel nodes (`head` and
    `tail`, holding no real key or value) eliminate special-casing
    "the list is empty" or "this is the first/last real node" in
    every pointer operation below.
    """

    def __init__(self, capacity: int) -> None:
        self._capacity = capacity
        self._nodes: dict[int, _Node] = {}

        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    def _remove(self, node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_most_recent_end(self, node: _Node) -> None:
        previous_most_recent = self._tail.prev
        previous_most_recent.next = node
        node.prev = previous_most_recent
        node.next = self._tail
        self._tail.prev = node

    def get(self, key: int) -> int:
        """Returns the value for `key`, marking it as the most
        recently used entry. Returns `-1` if `key` is not present,
        matching the classic problem's own convention (rather than
        raising a `KeyError`)."""
        if key not in self._nodes:
            return -1

        node = self._nodes[key]
        self._remove(node)
        self._add_to_most_recent_end(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        """Inserts or updates `key` with `value`, marking it as
        the most recently used entry. If the cache is already at
        capacity and `key` is new, the least-recently-used entry
        is evicted first."""
        if key in self._nodes:
            node = self._nodes[key]
            node.value = value
            self._remove(node)
            self._add_to_most_recent_end(node)
            return

        if len(self._nodes) >= self._capacity:
            least_recently_used = self._head.next
            self._remove(least_recently_used)
            del self._nodes[least_recently_used.key]

        new_node = _Node(key, value)
        self._nodes[key] = new_node
        self._add_to_most_recent_end(new_node)
