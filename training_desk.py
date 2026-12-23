
from collections import deque


# ============================================================
# 1. Circular Linked List: Agent Nodes
# ============================================================

class AgentNode:
    """A node in the circular linked list of help-desk agents."""

    def __init__(self, name):
        self.name = name
        self.next = None


def make_agent_ring(agents):
    """Create a circular linked list of agents."""

    head = None
    tail = None

    for name in agents:
        node = AgentNode(name)

        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node

    if tail is not None:
        tail.next = head

    return head


# ============================================================
# 2. Doubly Linked List: Active Dispatch History
# ============================================================

class HistoryNode:
    """A node in the doubly linked dispatch history."""

    def __init__(self, ticket_id, agent):
        self.ticket_id = ticket_id
        self.agent = agent
        self.prev = None
        self.next = None


# ============================================================
# 3. Singly Linked List: Audit Log
# ============================================================

class AuditNode:
    """A node in the singly linked audit log."""

    def __init__(self, action, ticket_id, agent):
        self.action = action
        self.ticket_id = ticket_id
        self.agent = agent
        self.next = None


# ============================================================
# 4. Training Help Desk
# ============================================================

class TrainingDesk:

    def __init__(self, agents):

        # Validate agents
        if not isinstance(agents, (list, tuple)):
            raise ValueError("Agents must be provided as a list or tuple")

        if not agents:
            raise ValueError("At least one agent is required")

        if any(
            not isinstance(name, str) or not name.strip()
            for name in agents
        ):
            raise ValueError("Agent names must be non-empty strings")

        if len(set(name.strip() for name in agents)) != len(agents):
            raise ValueError("Agent names must be unique")

        # Circular linked list of agents
        self.agent_head = make_agent_ring(
            [name.strip() for name in agents]
        )
        self.current_agent = self.agent_head

        # Deque: pending tickets
        self.pending_tickets = deque()

        # Dictionary: ticket records
        self.tickets = {}

        # Stack: active dispatch records
        self.dispatch_stack = []

        # Doubly linked list: active history
        self.history_head = None
        self.history_tail = None

        # Singly linked list: audit log
        self.audit_head = None
        self.audit_tail = None

    # --------------------------------------------------------
    # Internal helper: Add audit record
    # --------------------------------------------------------

    def _log(self, action, ticket_id, agent=None):

        node = AuditNode(action, ticket_id, agent)

        if self.audit_head is None:
            self.audit_head = node
            self.audit_tail = node
        else:
            self.audit_tail.next = node
            self.audit_tail = node

    # --------------------------------------------------------
    # Internal helper: Add to active history
    # --------------------------------------------------------

    def _add_history(self, ticket_id, agent):

        node = HistoryNode(ticket_id, agent)

        if self.history_head is None:
            self.history_head = node
            self.history_tail = node
        else:
            node.prev = self.history_tail
            self.history_tail.next = node
            self.history_tail = node

    # --------------------------------------------------------
    # Internal helper: Remove latest history record
    # --------------------------------------------------------

    def _remove_history(self):

        if self.history_tail is None:
            return None

        node = self.history_tail

        if node.prev is None:
            self.history_head = None
            self.history_tail = None
        else:
            self.history_tail = node.prev
            self.history_tail.next = None

        node.prev = None
        node.next = None

        return node

    # --------------------------------------------------------
    # Add ticket
    # --------------------------------------------------------

    def add(self, ticket_id, title):

        if not isinstance(ticket_id, str) or not ticket_id.strip():
            raise ValueError("Ticket ID must be a non-empty string")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Ticket title must be a non-empty string")

        ticket_id = ticket_id.strip()
        title = title.strip()

        if ticket_id in self.tickets:
            raise ValueError("Ticket ID already exists")

        self.tickets[ticket_id] = {
            "title": title,
            "status": "pending"
        }

        self.pending_tickets.append(ticket_id)

        self._log("add", ticket_id)

    # --------------------------------------------------------
    # Get ticket status
    # --------------------------------------------------------

    def status(self, ticket_id):

        if ticket_id not in self.tickets:
            raise KeyError(ticket_id)

        return self.tickets[ticket_id]["status"]

    # --------------------------------------------------------
    # Dispatch ticket
    # --------------------------------------------------------

    def dispatch(self):

        if not self.pending_tickets:
            return None

        ticket_id = self.pending_tickets.popleft()

        agent = self.current_agent.name
        previous_agent = self.current_agent

        # Move to next agent
        self.current_agent = self.current_agent.next

        # Update ticket status
        self.tickets[ticket_id]["status"] = "dispatched"

        # Save dispatch record for undo
        record = {
            "ticket_id": ticket_id,
            "agent": agent,
            "previous_agent": previous_agent
        }

        self.dispatch_stack.append(record)

        # Add to active history
        self._add_history(ticket_id, agent)

        # Audit record
        self._log("dispatch", ticket_id, agent)

        return ticket_id, agent

    # --------------------------------------------------------
    # Undo latest dispatch
    # --------------------------------------------------------

    def undo(self):

        if not self.dispatch_stack:
            return None

        record = self.dispatch_stack.pop()

        ticket_id = record["ticket_id"]
        agent = record["agent"]

        # Restore ticket to the front of pending queue
        self.pending_tickets.appendleft(ticket_id)

        # Restore ticket status
        self.tickets[ticket_id]["status"] = "pending"

        # Restore agent pointer
        self.current_agent = record["previous_agent"]

        # Remove from active history
        self._remove_history()

        # Audit undo
        self._log("undo", ticket_id, agent)

        return ticket_id, agent

    # --------------------------------------------------------
    # Return pending ticket IDs
    # --------------------------------------------------------

    def pending(self):

        return list(self.pending_tickets)

    # --------------------------------------------------------
    # Return active dispatch history
    # --------------------------------------------------------

    def history(self, newest_first=False):

        result = []

        if newest_first:
            current = self.history_tail

            while current is not None:
                result.append(
                    (current.ticket_id, current.agent)
                )
                current = current.prev

        else:
            current = self.history_head

            while current is not None:
                result.append(
                    (current.ticket_id, current.agent)
                )
                current = current.next

        return result

    # --------------------------------------------------------
    # Return complete audit log
    # --------------------------------------------------------

    def audit(self):

        result = []
        current = self.audit_head

        while current is not None:
            result.append(
                (
                    current.action,
                    current.ticket_id,
                    current.agent
                )
            )
            current = current.next

        return result