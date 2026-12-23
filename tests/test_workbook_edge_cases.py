"""Additional edge-case tests mapped directly to the Week 4 DSA workbook."""

import unittest

from practice import (
    SNode, make_singly, values, reverse_singly, merge_sorted,
    DNode, walk_doubly, detach, LRUCache,
    make_ring, round_robin, cycle_entry, break_cycle,
    tally, ChainedMap, GrowingMap,
    reverse_text, balanced, MinStack,
    serve, LinkedQueue, RingQueue,
)
from training_desk import TrainingDesk


class TestWorkbookLinkedListEdges(unittest.TestCase):
    def test_p01_empty_singleton_and_duplicates(self):
        self.assertIsNone(make_singly([]))
        self.assertEqual(values(None), [])
        one = make_singly([7])
        self.assertEqual(values(one), [7])
        self.assertIsNone(one.next)
        self.assertEqual(values(make_singly([4, 4, 9])), [4, 4, 9])
        self.assertIs(one.next, None)

    def test_p02_reversal_reuses_exact_nodes_with_equal_values(self):
        first = SNode("same")
        second = SNode("same")
        first.next = second
        result = reverse_singly(first)
        self.assertIs(result, second)
        self.assertIs(result.next, first)
        self.assertIsNone(first.next)
        self.assertIsNone(reverse_singly(None))
        self.assertIs(reverse_singly(result), first)

    def test_p03_merge_is_stable_on_ties_and_reuses_nodes(self):
        left_first = SNode("1L")
        left_last = SNode("3L")
        left_first.next = left_last
        right_first = SNode("1R")
        right_last = SNode("2R")
        right_first.next = right_last
        # Compare by numeric key while preserving distinct node identities.
        left_first.value, left_last.value = 1, 3
        right_first.value, right_last.value = 1, 2
        merged = merge_sorted(left_first, right_first)
        self.assertIs(merged, left_first)
        self.assertIs(merged.next, right_first)
        self.assertIs(merged.next.next, right_last)
        self.assertIs(merged.next.next.next, left_last)
        self.assertEqual(values(merged), [1, 1, 2, 3])
        self.assertEqual(values(merge_sorted(None, make_singly([1, 2]))), [1, 2])
        self.assertEqual(values(merge_sorted(make_singly([1]), None)), [1])

    def test_p04_none_singleton_and_both_directions(self):
        self.assertEqual(walk_doubly(None), [])
        only = DNode("only")
        self.assertEqual(walk_doubly(only), ["only"])
        a, b, c = DNode("A"), DNode("B"), DNode("C")
        a.next, b.prev, b.next, c.prev = b, a, c, b
        self.assertEqual(walk_doubly(a), ["A", "B", "C"])
        self.assertEqual(walk_doubly(c, backward=True), ["C", "B", "A"])

    def test_p05_detach_head_tail_middle_and_singleton(self):
        a, b, c = DNode("A"), DNode("B"), DNode("C")
        a.next, b.prev, b.next, c.prev = b, a, c, b
        head, tail = detach(a, c, b)
        self.assertIs(head, a)
        self.assertIs(tail, c)
        self.assertIs(a.next, c)
        self.assertIs(c.prev, a)
        self.assertIsNone(b.prev)
        self.assertIsNone(b.next)
        head, tail = detach(a, c, a)
        self.assertIs(head, c)
        self.assertIs(tail, c)
        self.assertIsNone(c.prev)
        head, tail = detach(c, c, c)
        self.assertIsNone(head)
        self.assertIsNone(tail)
        self.assertIsNone(c.prev)
        self.assertIsNone(c.next)


class TestWorkbookLRUEdges(unittest.TestCase):
    def test_p06_capacity_one_none_and_overwrite(self):
        cache = LRUCache(1)
        cache.put("first", None)
        self.assertIsNone(cache.get("first"))
        cache.put("first", 10)
        self.assertEqual(cache.get("first"), 10)
        cache.put("second", 20)
        with self.assertRaises(KeyError):
            cache.get("first")
        self.assertEqual(cache.get("second"), 20)

    def test_p06_capacity_must_be_positive_integer(self):
        for capacity in (0, -1, 1.5, True):
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    LRUCache(capacity)


class TestWorkbookCircularAndCycleEdges(unittest.TestCase):
    def test_p07_empty_zero_singleton_and_multiple_laps(self):
        self.assertIsNone(make_ring([]))
        self.assertEqual(round_robin(None, 5), [])
        ring = make_ring(["A", "B", "C"])
        self.assertEqual(round_robin(ring, 0), [])
        self.assertEqual(round_robin(ring, 5), ["A", "B", "C", "A", "B"])
        self.assertEqual(round_robin(make_ring(["X"]), 4), ["X"] * 4)

    def test_p07_rejects_invalid_step_counts(self):
        for steps in (-1, 1.5, True):
            with self.subTest(steps=steps):
                with self.assertRaises(ValueError):
                    round_robin(make_ring(["A"]), steps)

    def test_p08_acyclic_repeated_values_is_not_a_cycle(self):
        first, second, third = SNode("x"), SNode("x"), SNode("x")
        first.next = second
        second.next = third
        self.assertIsNone(cycle_entry(first))

    def test_p08_detects_self_loop_and_cycle_at_head(self):
        only = SNode("only")
        only.next = only
        self.assertIs(cycle_entry(only), only)
        a, b, c = SNode("A"), SNode("B"), SNode("C")
        a.next, b.next, c.next = b, c, a
        self.assertIs(cycle_entry(a), a)

    def test_p08_detects_middle_cycle_by_identity(self):
        a, b, c, d = [SNode(value) for value in "ABCD"]
        a.next, b.next, c.next, d.next = b, c, d, b
        self.assertIs(cycle_entry(a), b)

    def test_p09_breaks_middle_cycle_and_preserves_first_visit_order(self):
        a, b, c, d = [SNode(value) for value in "ABCD"]
        a.next, b.next, c.next, d.next = b, c, d, b
        self.assertEqual(break_cycle(a), 3)
        self.assertEqual(values(a), list("ABCD"))
        self.assertIsNone(d.next)

    def test_p09_breaks_self_loop_and_leaves_linear_chain_unchanged(self):
        only = SNode("only")
        only.next = only
        self.assertEqual(break_cycle(only), 1)
        self.assertIsNone(only.next)
        linear = make_singly([1, 2, 3])
        second = linear.next
        self.assertEqual(break_cycle(linear), 0)
        self.assertIs(linear.next, second)
        self.assertEqual(values(linear), [1, 2, 3])


class TestWorkbookHashTableEdges(unittest.TestCase):
    def test_p10_case_sensitive_and_empty_counts(self):
        self.assertEqual(tally(["x", "y", "x", "X"]), {"x": 2, "y": 1, "X": 1})
        self.assertEqual(tally([]), {})

    def test_p11_collision_update_none_delete_and_missing_keys(self):
        table = ChainedMap()
        table.put(1, "one")
        table.put(5, None)
        table.put(9, "nine")
        self.assertEqual(len(table), 3)
        self.assertEqual(table.get(1), "one")
        self.assertIsNone(table.get(5))
        self.assertEqual(table.get(9), "nine")
        table.put(5, "updated")
        self.assertEqual(len(table), 3)
        self.assertEqual(table.delete(5), "updated")
        self.assertEqual(len(table), 2)
        with self.assertRaises(KeyError):
            table.get(5)
        with self.assertRaises(KeyError):
            table.delete(5)

    def test_p12_resize_threshold_rehash_update_none_and_delete(self):
        table = GrowingMap()
        table.put(1, "one")
        table.put(5, None)
        table.put(9, "nine")
        self.assertEqual(table.capacity, 4)
        table.put(5, "updated")
        self.assertEqual(table.capacity, 4)
        self.assertEqual(len(table), 3)
        table.put(13, "thirteen")
        self.assertEqual(table.capacity, 8)
        self.assertEqual(len(table), 4)
        self.assertEqual(table.get(1), "one")
        self.assertEqual(table.get(5), "updated")
        self.assertEqual(table.get(9), "nine")
        self.assertEqual(table.get(13), "thirteen")
        self.assertEqual(table.delete(13), "thirteen")
        self.assertEqual(len(table), 3)


class TestWorkbookStackEdges(unittest.TestCase):
    def test_p13_repeated_characters_and_empty_string(self):
        self.assertEqual(reverse_text("Data!"), "!ataD")
        self.assertEqual(reverse_text("aaab"), "baaa")
        self.assertEqual(reverse_text(""), "")

    def test_p14_valid_invalid_and_empty_brackets(self):
        self.assertTrue(balanced("a[()]z"))
        self.assertTrue(balanced(""))
        self.assertFalse(balanced("([)]"))
        self.assertFalse(balanced("]"))
        self.assertFalse(balanced("(("))

    def test_p15_duplicate_minimum_values(self):
        stack = MinStack()
        for value in (3, 1, 1, 2):
            stack.push(value)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.pop(), 1)
        self.assertEqual(stack.minimum(), 1)
        self.assertEqual(stack.pop(), 1)
        self.assertEqual(stack.minimum(), 3)


class TestWorkbookQueueEdges(unittest.TestCase):
    def test_p16_zero_and_large_count_without_mutating_input(self):
        tickets = ["A", "B", "C"]
        self.assertEqual(serve(tickets, 0), ([], tickets))
        self.assertEqual(serve(tickets, 10), (tickets, []))
        self.assertEqual(tickets, ["A", "B", "C"])

    def test_p17_none_value_drain_and_refill(self):
        queue = LinkedQueue()
        queue.enqueue(None)
        self.assertIsNone(queue.peek())
        self.assertIsNone(queue.dequeue())
        self.assertIsNone(queue.head)
        self.assertIsNone(queue.tail)
        queue.enqueue("A")
        queue.enqueue("B")
        self.assertEqual(queue.dequeue(), "A")
        self.assertEqual(queue.dequeue(), "B")
        self.assertIsNone(queue.head)
        self.assertIsNone(queue.tail)
        queue.enqueue("refill")
        self.assertEqual(queue.dequeue(), "refill")

    def test_p18_capacity_one_none_and_length(self):
        queue = RingQueue(1)
        queue.enqueue(None)
        self.assertEqual(len(queue), 1)
        self.assertIsNone(queue.peek())
        self.assertIsNone(queue.dequeue())
        self.assertEqual(len(queue), 0)

    def test_p18_wraparound_fifo_and_full_error_preserves_state(self):
        queue = RingQueue(3)
        for item in "ABC":
            queue.enqueue(item)
        self.assertEqual(len(queue), 3)
        with self.assertRaises(OverflowError):
            queue.enqueue("D")
        self.assertEqual(len(queue), 3)
        self.assertEqual(queue.peek(), "A")
        self.assertEqual(queue.dequeue(), "A")
        queue.enqueue("D")
        self.assertEqual([queue.dequeue(), queue.dequeue(), queue.dequeue()], list("BCD"))
        self.assertEqual(len(queue), 0)


class TestTrainingDeskWorkbookScenario(unittest.TestCase):
    def test_required_scenario_and_eight_chronological_audit_events(self):
        desk = TrainingDesk(["Asha", "Ravi"])
        self.assertIsNone(desk.add("T1", "Python installation issue"))
        self.assertIsNone(desk.add("T2", "Database connection issue"))
        self.assertIsNone(desk.add("T3", "Git configuration issue"))
        self.assertEqual(desk.pending(), ["T1", "T2", "T3"])
        self.assertEqual(desk.dispatch(), ("T1", "Asha"))
        self.assertEqual(desk.dispatch(), ("T2", "Ravi"))
        self.assertEqual(desk.pending(), ["T3"])
        self.assertEqual(desk.undo(), ("T2", "Ravi"))
        self.assertEqual(desk.pending(), ["T2", "T3"])
        self.assertEqual(desk.history(), [("T1", "Asha")])
        self.assertEqual(desk.dispatch(), ("T2", "Ravi"))
        self.assertEqual(desk.dispatch(), ("T3", "Asha"))
        self.assertEqual(desk.pending(), [])
        self.assertEqual(
            desk.history(),
            [("T1", "Asha"), ("T2", "Ravi"), ("T3", "Asha")],
        )
        self.assertEqual(
            desk.audit(),
            [
                ("add", "T1", None),
                ("add", "T2", None),
                ("add", "T3", None),
                ("dispatch", "T1", "Asha"),
                ("dispatch", "T2", "Ravi"),
                ("undo", "T2", "Ravi"),
                ("dispatch", "T2", "Ravi"),
                ("dispatch", "T3", "Asha"),
            ],
        )

    def test_empty_dispatch_and_undo_do_not_change_state(self):
        desk = TrainingDesk(["Asha"])
        before = (desk.pending(), desk.history(), desk.audit(), desk.current_agent)
        self.assertIsNone(desk.dispatch())
        self.assertIsNone(desk.undo())
        self.assertEqual(desk.pending(), before[0])
        self.assertEqual(desk.history(), before[1])
        self.assertEqual(desk.audit(), before[2])
        self.assertIs(desk.current_agent, before[3])

    def test_duplicate_ticket_does_not_change_any_view(self):
        desk = TrainingDesk(["Asha"])
        desk.add("T1", "Original")
        before = (desk.pending(), desk.history(), desk.audit(), dict(desk.tickets))
        with self.assertRaises(ValueError):
            desk.add("T1", "Replacement")
        self.assertEqual(desk.pending(), before[0])
        self.assertEqual(desk.history(), before[1])
        self.assertEqual(desk.audit(), before[2])
        self.assertEqual(desk.tickets, before[3])


if __name__ == "__main__":
    unittest.main()
