"""Tests for data_structures module."""

import pytest

from src.utils.data_structures import LRUCache, LinkedList, Queue, Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push(10)
        assert s.peek() == 10
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push("a")
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty() is True
        assert s.size() == 0

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="empty stack"):
            s.peek()

    def test_iter(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert list(s) == [3, 2, 1]

    def test_repr(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([2, 1])"


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"

    def test_front(self):
        q = Queue()
        q.enqueue(10)
        assert q.front() == 10
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.size() == 3

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.clear()
        assert q.is_empty() is True

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="empty queue"):
            q.front()

    def test_iter(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert list(q) == [1, 2, 3]

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"


class TestLRUCache:
    def test_put_and_get(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        assert cache.get("a") == 1
        assert cache.get("b") == 2

    def test_get_missing_returns_none(self):
        cache = LRUCache(2)
        assert cache.get("missing") is None

    def test_eviction(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        assert cache.get("a") is None
        assert cache.get("b") == 2
        assert cache.get("c") == 3

    def test_access_refreshes_order(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")
        cache.put("c", 3)
        assert cache.get("a") == 1
        assert cache.get("b") is None

    def test_update_existing_key(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("a", 10)
        assert cache.get("a") == 10
        assert cache.size == 1

    def test_contains(self):
        cache = LRUCache(2)
        cache.put("x", 42)
        assert cache.contains("x") is True
        assert cache.contains("y") is False

    def test_size_and_capacity(self):
        cache = LRUCache(3)
        assert cache.capacity == 3
        assert cache.size == 0
        cache.put("a", 1)
        assert cache.size == 1

    def test_clear(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.clear()
        assert cache.size == 0
        assert cache.get("a") is None

    def test_invalid_capacity_raises(self):
        with pytest.raises(ValueError, match="at least 1"):
            LRUCache(0)

    def test_repr(self):
        cache = LRUCache(5)
        cache.put("a", 1)
        assert repr(cache) == "LRUCache(capacity=5, size=1)"


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        assert ll.to_list() == [2, 1]

    def test_remove_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.remove(1) is True
        assert ll.to_list() == [2]

    def test_remove_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(2) is True
        assert ll.to_list() == [1, 3]

    def test_remove_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(3) is True
        assert ll.to_list() == [1, 2]

    def test_remove_nonexistent(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.remove(99) is False

    def test_remove_from_empty(self):
        ll = LinkedList()
        assert ll.remove(1) is False

    def test_find(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        assert ll.find(10) is True
        assert ll.find(30) is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size == 0
        ll.append(1)
        ll.append(2)
        assert ll.size == 2
        ll.remove(1)
        assert ll.size == 1

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_iter(self):
        ll = LinkedList()
        ll.append("a")
        ll.append("b")
        ll.append("c")
        assert list(ll) == ["a", "b", "c"]

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"
