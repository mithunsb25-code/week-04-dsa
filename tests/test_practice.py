
import unittest

from practice import (
    SNode, make_singly, values, reverse_singly, merge_sorted,
    DNode, walk_doubly, detach,
    LRUCache,
    make_ring, round_robin, cycle_entry, break_cycle,
    tally, ChainedMap, GrowingMap,
    reverse_text, balanced, MinStack,
    serve, LinkedQueue, RingQueue
)


class TestLinkedLists(unittest.TestCase):

    def test_make_singly_and_values(self):
        head = make_singly([1, 2, 3])
        self.assertEqual(values(head), [1, 2, 3])

    def test_empty_singly_list(self):
        self.assertIsNone(make_singly([]))
        self.assertEqual(values(None), [])

    def test_reverse_singly(self):
        head = make_singly([1, 2, 3])
        reversed_head = reverse_singly(head)
        self.assertEqual(values(reversed_head), [3, 2, 1])

    def test_reverse_empty_list(self):
        self.assertIsNone(reverse_singly(None))

    def test_merge_sorted_lists(self):
        left = make_singly([1, 3, 5])
        right = make_singly([2, 4, 6])

        merged = merge_sorted(left, right)

        self.assertEqual(values(merged), [1, 2, 3, 4, 5, 6])

    def test_merge_with_empty_list(self):
        right = make_singly([2, 4])
        merged = merge_sorted(None, right)

        self.assertEqual(values(merged), [2, 4])


class TestDoublyLinkedLists(unittest.TestCase):

    def setUp(self):
        self.a = DNode("A")
        self.b = DNode("B")
        self.c = DNode("C")

        self.a.next = self.b
        self.b.prev = self.a
        self.b.next = self.c
        self.c.prev = self.b

    def test_forward_traversal(self):
        self.assertEqual(
            walk_doubly(self.a),
            ["A", "B", "C"]
        )

    def test_backward_traversal(self):
        self.assertEqual(
            walk_doubly(self.c, backward=True),
            ["C", "B", "A"]
        )

    def test_detach_middle_node(self):
        head, tail = detach(self.a, self.c, self.b)

        self.assertIs(head, self.a)
        self.assertIs(tail, self.c)
        self.assertIs(self.a.next, self.c)
        self.assertIs(self.c.prev, self.a)
        self.assertIsNone(self.b.prev)
        self.assertIsNone(self.b.next)

    def test_detach_head_node(self):
        head, tail = detach(self.a, self.c, self.a)

        self.assertIs(head, self.b)
        self.assertIs(tail, self.c)
        self.assertIsNone(self.b.prev)

    def test_detach_tail_node(self):
        head, tail = detach(self.a, self.c, self.c)

        self.assertIs(head, self.a)
        self.assertIs(tail, self.b)
        self.assertIsNone(self.b.next)


class TestLRUCache(unittest.TestCase):

    def test_put_and_get(self):
        cache = LRUCache(2)
        cache.put("A", 10)
        cache.put("B", 20)

        self.assertEqual(cache.get("A"), 10)
        self.assertEqual(cache.get("B"), 20)

    def test_lru_eviction(self):
        cache = LRUCache(2)
        cache.put("A", 10)
        cache.put("B", 20)
        cache.get("A")
        cache.put("C", 30)

        self.assertEqual(cache.get("A"), 10)
        self.assertEqual(cache.get("C"), 30)

        with self.assertRaises(KeyError):
            cache.get("B")

    def test_update_existing_key(self):
        cache = LRUCache(2)
        cache.put("A", 10)
        cache.put("A", 99)

        self.assertEqual(cache.get("A"), 99)
        self.assertEqual(len(cache.cache), 1)

    def test_invalid_capacity(self):
        for capacity in (0, -1, 1.5, True):
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    LRUCache(capacity)


class TestCircularLinkedLists(unittest.TestCase):

    def test_round_robin(self):
        head = make_ring(["A", "B", "C"])

        self.assertEqual(
            round_robin(head, 5),
            ["A", "B", "C", "A", "B"]
        )

    def test_empty_ring(self):
        self.assertIsNone(make_ring([]))
        self.assertEqual(round_robin(None, 3), [])

    def test_invalid_round_robin_steps(self):
        head = make_ring(["A"])

        for steps in (-1, 1.5, True):
            with self.subTest(steps=steps):
                with self.assertRaises(ValueError):
                    round_robin(head, steps)

    def test_cycle_entry(self):
        a = SNode("A")
        b = SNode("B")
        c = SNode("C")

        a.next_node = b
        b.next_node = c
        c.next_node = b

        self.assertIs(cycle_entry(a), b)

    def test_no_cycle(self):
        head = make_singly(["A", "B", "C"])
        self.assertIsNone(cycle_entry(head))

    def test_break_cycle(self):
        a = SNode("A")
        b = SNode("B")
        c = SNode("C")
        d = SNode("D")

        a.next_node = b
        b.next_node = c
        c.next_node = d
        d.next_node = b

        self.assertEqual(break_cycle(a), 3)
        self.assertEqual(values(a), ["A", "B", "C", "D"])
        self.assertIsNone(cycle_entry(a))

    def test_break_cycle_without_cycle(self):
        head = make_singly(["A", "B", "C"])

        self.assertEqual(break_cycle(head), 0)
        self.assertEqual(values(head), ["A", "B", "C"])


class TestHashMaps(unittest.TestCase):

    def test_word_frequency(self):
        self.assertEqual(
            tally(["apple", "banana", "apple"]),
            {"apple": 2, "banana": 1}
        )

    def test_chained_map_put_get_update(self):
        data = ChainedMap()
        data.put("name", "Asha")
        data.put("name", "Ravi")

        self.assertEqual(data.get("name"), "Ravi")
        self.assertEqual(len(data), 1)

    def test_chained_map_delete(self):
        data = ChainedMap()
        data.put("A", 10)
        data.delete("A")

        self.assertEqual(len(data), 0)

        with self.assertRaises(KeyError):
            data.get("A")

    def test_chained_map_missing_key(self):
        data = ChainedMap()

        with self.assertRaises(KeyError):
            data.get("missing")

        with self.assertRaises(KeyError):
            data.delete("missing")

    def test_growing_map_resizes(self):
        data = GrowingMap()

        for number in range(4):
            data.put(f"K{number}", number)

        self.assertEqual(data.capacity, 8)

        for number in range(4):
            self.assertEqual(data.get(f"K{number}"), number)

    def test_growing_map_updates_existing_key(self):
        data = GrowingMap()
        data.put("A", 10)
        original_capacity = data.capacity

        data.put("A", 99)

        self.assertEqual(data.get("A"), 99)
        self.assertEqual(len(data), 1)
        self.assertEqual(data.capacity, original_capacity)


class TestStacks(unittest.TestCase):

    def test_reverse_text(self):
        self.assertEqual(reverse_text("hello"), "olleh")

    def test_reverse_empty_text(self):
        self.assertEqual(reverse_text(""), "")

    def test_balanced_brackets(self):
        self.assertTrue(balanced("{[()]}"))
        self.assertTrue(balanced("text (hello)"))

    def test_unbalanced_brackets(self):
        self.assertFalse(balanced("([)]"))
        self.assertFalse(balanced("((("))
        self.assertFalse(balanced(")"))

    def test_min_stack(self):
        stack = MinStack()
        stack.push(5)
        stack.push(2)
        stack.push(8)

        self.assertEqual(stack.peek(), 8)
        self.assertEqual(stack.minimum(), 2)
        self.assertEqual(stack.pop(), 8)
        self.assertEqual(stack.minimum(), 2)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.minimum(), 5)

    def test_min_stack_empty(self):
        stack = MinStack()

        with self.assertRaises(IndexError):
            stack.pop()

        with self.assertRaises(IndexError):
            stack.peek()

        with self.assertRaises(IndexError):
            stack.minimum()

    def test_min_stack_invalid_value(self):
        stack = MinStack()

        with self.assertRaises(ValueError):
            stack.push(True)

        with self.assertRaises(ValueError):
            stack.push(2.5)


class TestQueues(unittest.TestCase):

    def test_serve_tickets(self):
        served, remaining = serve(
            ["T1", "T2", "T3", "T4"], 2
        )

        self.assertEqual(served, ["T1", "T2"])
        self.assertEqual(remaining, ["T3", "T4"])

    def test_serve_more_than_available(self):
        served, remaining = serve(["T1", "T2"], 5)

        self.assertEqual(served, ["T1", "T2"])
        self.assertEqual(remaining, [])

    def test_serve_invalid_count(self):
        for count in (-1, 1.5, True):
            with self.subTest(count=count):
                with self.assertRaises(ValueError):
                    serve(["T1"], count)

    def test_linked_queue(self):
        queue = LinkedQueue()
        queue.enqueue("A")
        queue.enqueue("B")

        self.assertEqual(queue.peek(), "A")
        self.assertEqual(queue.dequeue(), "A")
        self.assertEqual(queue.dequeue(), "B")

    def test_linked_queue_empty(self):
        queue = LinkedQueue()

        with self.assertRaises(IndexError):
            queue.dequeue()

        with self.assertRaises(IndexError):
            queue.peek()

    def test_ring_queue(self):
        queue = RingQueue(3)
        queue.enqueue("A")
        queue.enqueue("B")
        queue.enqueue("C")

        self.assertEqual(queue.dequeue(), "A")
        queue.enqueue("D")

        self.assertEqual(queue.dequeue(), "B")
        self.assertEqual(queue.dequeue(), "C")
        self.assertEqual(queue.dequeue(), "D")

    def test_ring_queue_empty_and_full(self):
        queue = RingQueue(2)

        with self.assertRaises(IndexError):
            queue.dequeue()

        queue.enqueue("A")
        queue.enqueue("B")

        with self.assertRaises(OverflowError):
            queue.enqueue("C")

    def test_ring_queue_invalid_capacity(self):
        for capacity in (0, -1, 2.5, True):
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    RingQueue(capacity)


if __name__ == "__main__":
    unittest.main()
