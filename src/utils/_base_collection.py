"""Base class for list-backed collections (Stack, Queue)."""

from typing import Generic, List, TypeVar

T = TypeVar("T")


class BaseListCollection(Generic[T]):
    """Provides shared storage and housekeeping for list-backed collections."""

    def __init__(self) -> None:
        self._items: List[T] = []

    def is_empty(self) -> bool:
        """Check if the collection is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the collection."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the collection."""
        self._items.clear()
