from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable, Tuple


@dataclass
class Node:
    value: int
    next: Optional["Node"] = None


class LinkedList:
    def __init__(self, values: Iterable[int] = ()):
        self.head: Optional[Node] = None
        for v in values:
            self.append(v)

    def append(self, value: int) -> None:
        n = Node(value)
        if not self.head:
            self.head = n
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = n

    def to_list(self) -> list[int]:
        out, cur = [], self.head
        while cur:
            out.append(cur.value)
            cur = cur.next
        return out

    def reverse(self) -> None:
        prev, cur = None, self.head
        while cur:
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt
        self.head = prev

    def sort(self) -> None:
        self.head = _merge_sort(self.head)


def _split(head: Optional[Node]) -> Tuple[Optional[Node], Optional[Node]]:
    if not head or not head.next:
        return head, None
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next  # type: ignore[assignment]
        fast = fast.next.next
    mid = slow.next  # type: ignore[union-attr]
    slow.next = None  # type: ignore[union-attr]
    return head, mid


def _merge(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    dummy = tail = Node(0)
    while a and b:
        if a.value <= b.value:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def _merge_sort(head: Optional[Node]) -> Optional[Node]:
    if not head or not head.next:
        return head
    left, right = _split(head)
    return _merge(_merge_sort(left), _merge_sort(right))


def merge_sorted_lists(l1: LinkedList, l2: LinkedList) -> LinkedList:
    out = LinkedList()
    out.head = _merge(l1.head, l2.head)
    return out


if __name__ == "__main__":
    ll = LinkedList([4, 2, 7, 5, 8, 1, 3, 6])
    print("Original:", ll.to_list())
    ll.reverse()
    print("Reversed:", ll.to_list())
    ll.sort()
    print("Sorted:", ll.to_list())

    a = LinkedList([1, 3, 5, 7])
    b = LinkedList([2, 4, 6, 8])
    merged = merge_sorted_lists(a, b)
    print("Merged:", merged.to_list())
