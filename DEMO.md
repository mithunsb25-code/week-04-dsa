# Week 4 – Training Help Desk Demonstration

## 1. Project Overview

The Training Help Desk is a practical demonstration of how different data structures can work together in a real-world application.

It manages training support tickets, assigns tickets to available agents, tracks dispatch history, supports undo operations, and maintains an audit log.

The project combines six data structures:

1. Deque – manages pending support tickets.
2. Circular Singly Linked List – rotates between available agents.
3. Dictionary – stores ticket records for quick lookup.
4. Stack – stores dispatch operations for undo.
5. Doubly Linked List – maintains dispatch history.
6. Singly Linked List – maintains a chronological audit log.

## 2. Running the Demonstration

Open PowerShell in the project folder:

```powershell
python
```

Start the Python interpreter and enter the following code.

### Step 1: Import the TrainingDesk class

```python
from training_desk import TrainingDesk
```

### Step 2: Create a help desk

```python
desk = TrainingDesk(["Asha", "Ravi"])
```

This creates a help desk with two available agents.

### Step 3: Add support tickets

```python
desk.add("T1", "Python installation issue")
desk.add("T2", "Database connection issue")
desk.add("T3", "Git configuration issue")
```

Three tickets are now waiting in the pending queue.

### Step 4: View pending tickets

```python
print("Pending:", desk.pending())
```

Expected output:

```text
Pending: ['T1', 'T2', 'T3']
```

### Step 5: Dispatch tickets

```python
print("Dispatch:", desk.dispatch())
print("Dispatch:", desk.dispatch())
```

Expected output:

```text
Dispatch: ('T1', 'Asha')
Dispatch: ('T2', 'Ravi')
```

The circular linked list rotates between agents automatically.

### Step 6: Undo the latest dispatch

```python
print("Undo:", desk.undo())
```

Expected output:

```text
Undo: ('T2', 'Ravi')
```

The ticket is returned to the pending queue, and the agent rotation is restored.

### Step 7: Dispatch the remaining tickets

```python
print("Dispatch:", desk.dispatch())
print("Dispatch:", desk.dispatch())
```

Expected output:

```text
Dispatch: ('T2', 'Ravi')
Dispatch: ('T3', 'Asha')
```

### Step 8: View dispatch history

```python
print("History:", desk.history())
print("Newest first:", desk.history(newest_first=True))
```

Expected output:

```text
History: [('T1', 'Asha'), ('T2', 'Ravi'), ('T3', 'Asha')]
Newest first: [('T3', 'Asha'), ('T2', 'Ravi'), ('T1', 'Asha')]
```

### Step 9: View the audit log

```python
print("Audit:", desk.audit())
```

Expected output:

```text
Audit: [
    ('add', 'T1', None),
    ('add', 'T2', None),
    ('add', 'T3', None),
    ('dispatch', 'T1', 'Asha'),
    ('dispatch', 'T2', 'Ravi'),
    ('undo', 'T2', 'Ravi'),
    ('dispatch', 'T2', 'Ravi'),
    ('dispatch', 'T3', 'Asha')
]
```

The audit log records ticket additions, dispatches, and undo operations in chronological order.

## 3. Data Structure Responsibilities

| Data structure | Responsibility |
|---|---|
| Deque | Maintains pending tickets and supports undo restoration |
| Circular linked list | Rotates agent assignments |
| Dictionary | Stores ticket records |
| Stack | Tracks the latest dispatch for undo |
| Doubly linked list | Maintains dispatch history in both directions |
| Singly linked list | Maintains the chronological audit log |

## 4. Validation and Error Handling

The Training Help Desk validates its input and handles invalid operations.

Examples include:

- Rejecting duplicate ticket IDs.
- Rejecting an empty agent list.
- Rejecting duplicate agent names.
- Raising `KeyError` when requesting an unknown ticket.
- Returning `None` when dispatching from an empty queue.
- Returning `None` when there is no dispatch to undo.

## 5. Time Complexity Analysis

Let:

- `n` = number of pending tickets.
- `h` = number of active dispatch-history entries.
- `a` = number of audit records.

| Operation | Time Complexity | Explanation |
|---|---:|---|
| `add()` | O(1) average | Dictionary insertion, deque append, and audit-tail append |
| `status()` | O(1) average | Dictionary lookup by ticket ID |
| `dispatch()` | O(1) | Removes the front ticket, pushes a dispatch record, appends history, and advances one agent link |
| `undo()` | O(1) | Pops the latest dispatch, restores the ticket at the front, removes the history tail, and restores the agent pointer |
| `pending()` | O(n) | Builds a new list containing all pending ticket IDs |
| `history()` | O(h) | Traverses the active history list |
| `audit()` | O(a) | Traverses the audit log |

The dictionary provides O(1) average lookup and insertion, with O(n) worst-case behaviour under heavy collisions. The audit log and dispatch history support O(1) append/removal at their maintained tails. Their public view methods take linear time because they return independent lists.

## 6. Running the Automated Tests


Exit the Python interpreter:

```python
exit()
```

Run the complete test suite from PowerShell:

```powershell
python -m unittest discover -s tests -v
```

The project contains 86 automated tests across the individual practical implementations, workbook edge cases, and Training Help Desk operations.

Expected final summary:

```text
Ran 86 tests

OK
```

## 7. Conclusion

The Training Help Desk demonstrates how multiple data structures can be combined to solve a practical problem.

It demonstrates queue management, circular scheduling, efficient record lookup, undo functionality, bidirectional history traversal, and chronological audit tracking.

The implementation is supported by automated unit tests and demonstrates the practical application of Week 4 Data Structures and Algorithms concepts.
