
import unittest

from training_desk import TrainingDesk


class TestTrainingDesk(unittest.TestCase):

    def setUp(self):
        """Create a fresh help desk before each test."""
        self.desk = TrainingDesk(["Asha", "Ravi"])

    # --------------------------------------------------------
    # 1. Agent validation
    # --------------------------------------------------------

    def test_empty_agent_list(self):
        with self.assertRaises(ValueError):
            TrainingDesk([])

    def test_duplicate_agent_names(self):
        with self.assertRaises(ValueError):
            TrainingDesk(["Asha", "Asha"])

    def test_invalid_agent_name(self):
        with self.assertRaises(ValueError):
            TrainingDesk(["Asha", ""])

    # --------------------------------------------------------
    # 2. Ticket creation and validation
    # --------------------------------------------------------

    def test_add_ticket(self):
        result = self.desk.add("T1", "Printer problem")

        self.assertIsNone(result)
        self.assertEqual(self.desk.status("T1"), "pending")
        self.assertEqual(self.desk.pending(), ["T1"])

    def test_duplicate_ticket_id(self):
        self.desk.add("T1", "Printer problem")

        with self.assertRaises(ValueError):
            self.desk.add("T1", "Network issue")

        self.assertEqual(self.desk.pending(), ["T1"])
        self.assertEqual(
            self.desk.tickets["T1"]["title"],
            "Printer problem"
        )

    def test_invalid_ticket_data(self):
        with self.assertRaises(ValueError):
            self.desk.add("", "Printer problem")

        with self.assertRaises(ValueError):
            self.desk.add("T1", "")

    def test_unknown_ticket_status(self):
        with self.assertRaises(KeyError):
            self.desk.status("T99")

    # --------------------------------------------------------
    # 3. Dispatch and agent rotation
    # --------------------------------------------------------

    def test_dispatch_assigns_agents_in_rotation(self):
        self.desk.add("T1", "Printer problem")
        self.desk.add("T2", "Network issue")

        self.assertEqual(self.desk.dispatch(), ("T1", "Asha"))
        self.assertEqual(self.desk.dispatch(), ("T2", "Ravi"))

        self.assertEqual(self.desk.status("T1"), "dispatched")
        self.assertEqual(self.desk.status("T2"), "dispatched")

    def test_dispatch_empty_queue(self):
        self.assertIsNone(self.desk.dispatch())

    def test_single_agent_rotation(self):
        desk = TrainingDesk(["Asha"])
        desk.add("T1", "First ticket")
        desk.add("T2", "Second ticket")

        self.assertEqual(desk.dispatch(), ("T1", "Asha"))
        self.assertEqual(desk.dispatch(), ("T2", "Asha"))

    # --------------------------------------------------------
    # 4. Undo
    # --------------------------------------------------------

    def test_undo_restores_ticket_and_agent(self):
        self.desk.add("T1", "Printer problem")

        self.assertEqual(self.desk.dispatch(), ("T1", "Asha"))
        self.assertEqual(self.desk.undo(), ("T1", "Asha"))

        self.assertEqual(self.desk.status("T1"), "pending")
        self.assertEqual(self.desk.pending(), ["T1"])
        self.assertEqual(self.desk.history(), [])

        self.assertEqual(self.desk.dispatch(), ("T1", "Asha"))

    def test_undo_without_dispatch(self):
        self.assertIsNone(self.desk.undo())

    def test_multiple_undo_operations(self):
        for number in range(1, 4):
            self.desk.add(f"T{number}", f"Ticket {number}")

        self.assertEqual(self.desk.dispatch(), ("T1", "Asha"))
        self.assertEqual(self.desk.dispatch(), ("T2", "Ravi"))

        self.assertEqual(self.desk.undo(), ("T2", "Ravi"))
        self.assertEqual(self.desk.undo(), ("T1", "Asha"))

        self.assertEqual(
            self.desk.pending(),
            ["T1", "T2", "T3"]
        )
        self.assertEqual(self.desk.history(), [])

        self.assertEqual(self.desk.dispatch(), ("T1", "Asha"))
        self.assertEqual(self.desk.dispatch(), ("T2", "Ravi"))

    # --------------------------------------------------------
    # 5. Dispatch history
    # --------------------------------------------------------

    def test_history_oldest_and_newest_first(self):
        self.desk.add("T1", "First ticket")
        self.desk.add("T2", "Second ticket")

        self.desk.dispatch()
        self.desk.dispatch()

        self.assertEqual(
            self.desk.history(),
            [("T1", "Asha"), ("T2", "Ravi")]
        )

        self.assertEqual(
            self.desk.history(newest_first=True),
            [("T2", "Ravi"), ("T1", "Asha")]
        )

    # --------------------------------------------------------
    # 6. Audit log
    # --------------------------------------------------------

    def test_audit_records_actions(self):
        self.desk.add("T1", "Printer problem")
        self.desk.dispatch()
        self.desk.undo()

        self.assertEqual(
            self.desk.audit(),
            [
                ("add", "T1", None),
                ("dispatch", "T1", "Asha"),
                ("undo", "T1", "Asha")
            ]
        )

    # --------------------------------------------------------
    # 7. Returned-list isolation
    # --------------------------------------------------------

    def test_returned_lists_do_not_change_internal_data(self):
        self.desk.add("T1", "Printer problem")

        pending_copy = self.desk.pending()
        pending_copy.clear()

        self.assertEqual(self.desk.pending(), ["T1"])

        self.desk.dispatch()

        history_copy = self.desk.history()
        history_copy.clear()

        self.assertEqual(
            self.desk.history(),
            [("T1", "Asha")]
        )

        audit_copy = self.desk.audit()
        audit_copy.clear()

        self.assertEqual(
            len(self.desk.audit()),
            2
        )


if __name__ == "__main__":
    unittest.main()

