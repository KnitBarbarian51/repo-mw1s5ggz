"""Custom data structure implementations."""

from typing import Dict, Generic, Iterator, List, Optional, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """A simple stack (LIFO) implementation."""

    def __init__(self) -> None:
        self._items: List[T] = []

    def push(self, item: T) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> T:
        """Remove and return the top item."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the stack."""
        self._items.clear()

    def __iter__(self) -> Iterator[T]:
        """Iterate over stack items from top to bottom."""
        return reversed(self._items)

    def __repr__(self) -> str:
        return f"Stack({list(reversed(self._items))})"


class Queue(Generic[T]):
    """A simple queue (FIFO) implementation."""

    def __init__(self) -> None:
        self._items: List[T] = []

    def enqueue(self, item: T) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> T:
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> T:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()

    def __iter__(self) -> Iterator[T]:
        """Iterate over queue items from front to back."""
        return iter(self._items)

    def __repr__(self) -> str:
        return f"Queue({self._items})"


class LRUCache(Generic[T]):
    """A Least Recently Used (LRU) cache implementation."""

    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("Capacity must be at least 1")
        self._capacity = capacity
        self._cache: Dict[str, T] = {}
        self._order: List[str] = []

    def get(self, key: str) -> Optional[T]:
        """Get a value from the cache. Returns None if not found."""
        if key not in self._cache:
            return None
        self._order.remove(key)
        self._order.append(key)
        return self._cache[key]

    def put(self, key: str, value: T) -> None:
        """Put a value in the cache, evicting the LRU item if at capacity."""
        if key in self._cache:
            self._order.remove(key)
        elif len(self._cache) >= self._capacity:
            evicted = self._order.pop(0)
            del self._cache[evicted]
        self._cache[key] = value
        self._order.append(key)

    def contains(self, key: str) -> bool:
        """Check if a key exists in the cache."""
        return key in self._cache

    @property
    def size(self) -> int:
        """Return the current number of items in the cache."""
        return len(self._cache)

    @property
    def capacity(self) -> int:
        """Return the cache capacity."""
        return self._capacity

    def clear(self) -> None:
        """Remove all items from the cache."""
        self._cache.clear()
        self._order.clear()

    def __repr__(self) -> str:
        return f"LRUCache(capacity={self._capacity}, size={self.size})"


class LinkedListNode(Generic[T]):
    """A node in a singly linked list."""

    def __init__(
        self, value: T, next_node: Optional["LinkedListNode[T]"] = None
    ) -> None:
        self.value = value
        self.next = next_node


class LinkedList(Generic[T]):
    """A singly linked list implementation."""

    def __init__(self) -> None:
        self._head: Optional[LinkedListNode[T]] = None
        self._size = 0

    def prepend(self, value: T) -> None:
        """Add a value to the front of the list."""
        self._head = LinkedListNode(value, self._head)
        self._size += 1

    def append(self, value: T) -> None:
        """Add a value to the end of the list."""
        new_node = LinkedListNode(value)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def remove(self, value: T) -> bool:
        """Remove the first occurrence of a value. Returns True if found."""
        if self._head is None:
            return False
        if self._head.value == value:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, value: T) -> bool:
        """Check if a value exists in the list."""
        current = self._head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def to_list(self) -> List[T]:
        """Convert the linked list to a Python list."""
        result: List[T] = []
        current = self._head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    @property
    def size(self) -> int:
        """Return the number of items in the list."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._head is None

    def __iter__(self) -> Iterator[T]:
        current = self._head
        while current is not None:
            yield current.value
            current = current.next

    def __repr__(self) -> str:
        return f"LinkedList({self.to_list()})"
