class SNode:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node

    @property
    def next_node(self):
        """Compatibility alias for existing exercises using next_node."""
        return self.next

    @next_node.setter
    def next_node(self, node):
        self.next = node


def make_singly(items):
    head = None
    tail = None

    for item in items:
        node = SNode(item)

        if head is None:
            head = node
            tail = node
        else:
            tail.next_node = node
            tail = node

    return head


def values(head):
    result = []
    current = head

    while current is not None:
        result.append(current.value)
        current = current.next_node

    return result


# P02 - Reverse a Singly Linked List
def reverse_singly(head):
    previous = None
    current = head

    while current is not None:
        next_node = current.next_node
        current.next_node = previous

        previous = current
        current = next_node

    return previous


# P03 - Merge Two Sorted Singly Linked Lists
def merge_sorted(left, right):
    dummy = SNode(None)
    tail = dummy

    while left is not None and right is not None:
        if left.value <= right.value:
            tail.next_node = left
            left = left.next_node
        else:
            tail.next_node = right
            right = right.next_node

        tail = tail.next_node

    if left is not None:
        tail.next_node = left
    else:
        tail.next_node = right

    return dummy.next_node


# P04 - Doubly Linked List
class DNode:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None


def walk_doubly(start, backward=False):
    result = []
    current = start

    while current is not None:
        result.append(current.value)

        if backward:
            current = current.prev
        else:
            current = current.next

    return result


# P05 - Detach a Node from a Doubly Linked List
def detach(head, tail, node):
    if node.prev is not None:
        node.prev.next = node.next
    else:
        head = node.next

    if node.next is not None:
        node.next.prev = node.prev
    else:
        tail = node.prev

    node.prev = None
    node.next = None

    return head, tail


# P06 - LRU Cache
class LRUNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        if (
            not isinstance(capacity, int)
            or isinstance(capacity, bool)
            or capacity <= 0
        ):
            raise ValueError("Capacity must be a positive integer")

        self.capacity = capacity
        self.cache = {}

        self.head = LRUNode(None, None)
        self.tail = LRUNode(None, None)

        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head

        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.cache:
            raise KeyError(key)

        node = self.cache[key]

        self._remove(node)
        self._add_to_front(node)

        return node.value

    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            self._remove(node)
            self._add_to_front(node)
            return

        node = LRUNode(key, value)
        self.cache[key] = node
        self._add_to_front(node)

        if len(self.cache) > self.capacity:
            least_used = self.tail.prev

            self._remove(least_used)
            del self.cache[least_used.key]


# P07 - Circular Linked List and Round-Robin Traversal
def make_ring(items):
    head = None
    tail = None

    for item in items:
        node = SNode(item)

        if head is None:
            head = node
            tail = node
        else:
            tail.next_node = node
            tail = node

    if tail is not None:
        tail.next_node = head

    return head


def round_robin(start, steps):
    if (
        not isinstance(steps, int)
        or isinstance(steps, bool)
        or steps < 0
    ):
        raise ValueError("steps must be a non-negative integer")

    result = []
    current = start

    for _ in range(steps):
        if current is None:
            break

        result.append(current.value)
        current = current.next_node

    return result


# P08 - Detect a Cycle in a Linked List
def cycle_entry(head):
    slow = head
    fast = head

    while fast is not None and fast.next_node is not None:
        slow = slow.next_node
        fast = fast.next_node.next_node

        if slow is fast:
            entry = head

            while entry is not slow:
                entry = entry.next_node
                slow = slow.next_node

            return entry

    return None


# P09 - Break a Cycle in a Linked List
def break_cycle(head):
    entry = cycle_entry(head)

    if entry is None:
        return 0

    cycle_length = 1
    current = entry.next_node

    while current is not entry:
        cycle_length += 1
        current = current.next_node

    current = entry

    while current.next_node is not entry:
        current = current.next_node

    current.next_node = None

    return cycle_length


# P10 - Word Frequency Counter Using a Dictionary
def tally(words):
    counts = {}

    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts


# P11 - Chained Hash Map
class ChainedMap:
    def __init__(self):
        self._capacity = 4
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0

    @property
    def capacity(self):
        return self._capacity

    def _bucket_index(self, key):
        return hash(key) % self._capacity

    def put(self, key, value):
        index = self._bucket_index(key)
        bucket = self._buckets[index]

        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return

        bucket.append([key, value])
        self._size += 1

    def get(self, key):
        index = self._bucket_index(key)
        bucket = self._buckets[index]

        for stored_key, stored_value in bucket:
            if stored_key == key:
                return stored_value

        raise KeyError(key)

    def delete(self, key):
        index = self._bucket_index(key)
        bucket = self._buckets[index]

        for position, pair in enumerate(bucket):
            if pair[0] == key:
                removed_value = pair[1]
                del bucket[position]
                self._size -= 1
                return removed_value

        raise KeyError(key)

    def __len__(self):
        return self._size


# P12 - Growing Hash Map
class GrowingMap(ChainedMap):
    def __init__(self):
        super().__init__()

    def _resize(self):
        old_buckets = self._buckets

        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]

        for bucket in old_buckets:
            for key, value in bucket:
                index = self._bucket_index(key)
                self._buckets[index].append([key, value])

    def put(self, key, value):
        index = self._bucket_index(key)

        # Update existing keys without resizing.
        for pair in self._buckets[index]:
            if pair[0] == key:
                pair[1] = value
                return

        # Resize before inserting if load factor would exceed 0.75.
        if (self._size + 1) / self._capacity > 0.75:
            self._resize()

        super().put(key, value)
 # P13 - Reverse Text Using a Stack
def reverse_text(text):
    stack = []

    for character in text:
        stack.append(character)

    reversed_characters = []

    while stack:
        reversed_characters.append(stack.pop())

    return "".join(reversed_characters)

# P14 - Balanced Brackets Using a Stack
def balanced(text):
    stack = []

    matching = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    opening = {'(', '[', '{'}

    for character in text:
        if character in opening:
            stack.append(character)

        elif character in matching:
            if not stack:
                return False

            if stack.pop() != matching[character]:
                return False

    return len(stack) == 0

# P15 - Minimum Stack
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Value must be an integer")

        self.stack.append(value)

        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

    def pop(self):
        if not self.stack:
            raise IndexError("Stack is empty")

        value = self.stack.pop()

        if value == self.min_stack[-1]:
            self.min_stack.pop()

        return value

    def peek(self):
        if not self.stack:
            raise IndexError("Stack is empty")

        return self.stack[-1]

    def minimum(self):
        if not self.min_stack:
            raise IndexError("Stack is empty")

        return self.min_stack[-1]

    # P16 - Serve Tickets Using a Deque
from collections import deque


def serve(tickets, count):
    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        raise ValueError("count must be a non-negative integer")

    queue = deque(tickets)

    served = []

    for _ in range(min(count, len(queue))):
        served.append(queue.popleft())

    remaining = list(queue)

    return served, remaining

# P17 - Linked Queue
class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, value):
        node = SNode(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next_node = node
            self.tail = node

    def dequeue(self):
        if self.head is None:
            raise IndexError("Queue is empty")

        value = self.head.value
        self.head = self.head.next_node

        if self.head is None:
            self.tail = None

        return value

    def peek(self):
        if self.head is None:
            raise IndexError("Queue is empty")

        return self.head.value

    # P18 - Circular Array Queue
class RingQueue:
    def __init__(self, capacity):
        if (
            not isinstance(capacity, int)
            or isinstance(capacity, bool)
            or capacity <= 0
        ):
            raise ValueError("Capacity must be a positive integer")

        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.size = 0

    def enqueue(self, value):
        if self.size == self.capacity:
            raise OverflowError("Queue is full")

        rear = (self.front + self.size) % self.capacity
        self.data[rear] = value
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("Queue is empty")

        value = self.data[self.front]
        self.data[self.front] = None

        self.front = (self.front + 1) % self.capacity
        self.size -= 1

        return value

    def peek(self):
        if self.size == 0:
            raise IndexError("Queue is empty")

        return self.data[self.front]

    def __len__(self):
        return self.size
