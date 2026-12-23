# Week 4 – Data Structures and Algorithms

## Project Overview

This project demonstrates the implementation and practical application of fundamental data structures and algorithms using Python.

It covers linked lists, hash maps, stacks, queues, circular buffers, and algorithmic techniques. It also includes a Training Help Desk application that combines multiple data structures to manage tickets, agent assignments, dispatch history, and audit records.

The project focuses on understanding how data structures work, implementing their operations, handling edge cases, and testing their behaviour.

## Learning Objectives

- Understand singly linked lists and doubly linked lists.
- Implement linked-list reversal, merging, and node deletion.
- Understand circular linked lists and cycle detection.
- Implement an LRU cache using a doubly linked list and dictionary.
- Build chained and dynamically resizing hash maps.
- Apply stacks to string reversal, bracket matching, and minimum-value tracking.
- Implement queues using deques, linked lists, and circular arrays.
- Analyse time complexity and choose suitable data structures for practical problems.
- Combine multiple data structures in a working application.

## Project Contents

### Section 1 – Theory

Contains answers to T01–T12, covering:

- Linked lists and their operations
- Reversing linked lists
- Doubly linked-list node removal
- LRU cache design
- Circular and cyclic linked lists
- Cycle detection
- Hash tables and collision handling
- Load factors and resizing
- Stack operations
- Bracket matching
- Queue operations
- Circular buffers

### Section 2 – Practical Programming Tasks

Contains implementations for P01–P18:

| Tasks | Topics |
|---|---|
| P01–P03 | Singly linked lists, reversal, and merging |
| P04–P05 | Doubly linked lists and node detachment |
| P06 | LRU cache |
| P07–P09 | Circular lists, cycle detection, and cycle removal |
| P10–P12 | Word frequency, chained hash maps, and growing hash maps |
| P13–P15 | Stack applications and MinStack |
| P16–P18 | Deque, linked queue, and ring queue |

### Section 3 – Training Help Desk

The Training Help Desk application combines six data structures:

| Data structure | Application |
|---|---|
| Deque | Stores pending tickets |
| Circular singly linked list | Rotates available agents |
| Dictionary | Stores ticket records |
| Stack | Tracks the latest dispatch for undo |
| Doubly linked list | Maintains dispatch history |
| Singly linked list | Maintains a chronological audit log |

The application supports:

- Adding tickets
- Checking ticket status
- Dispatching tickets to agents in rotation
- Undoing the latest dispatch
- Viewing pending tickets
- Viewing dispatch history
- Viewing the audit log
- Input validation and error handling

### Training Help Desk – Time Complexity Analysis

Let `n` be the number of pending tickets, `h` the number of active dispatch-history entries, and `a` the number of audit records.

| Operation | Time Complexity | Reason |
|---|---:|---|
| `add()` | O(1) average | Dictionary insertion, deque append, and audit-tail append |
| `status()` | O(1) average | Dictionary lookup |
| `dispatch()` | O(1) | Deque removal, stack append, history-tail append, and agent-pointer advance |
| `undo()` | O(1) | Stack pop, deque append-left, history-tail removal, and agent-pointer restore |
| `pending()` | O(n) | Copies pending ticket IDs into a new list |
| `history()` | O(h) | Traverses active history to build a new list |
| `audit()` | O(a) | Traverses the audit linked list to build a new list |

Dictionary operations are O(1) on average and O(n) in the worst case. The linked-list history and audit operations are O(1) at their maintained endpoints; returning their complete views requires traversal.

## Project Structure

```text
week_04_dsa/
│
├── answers.md
├── README.md
├── DEMO.md
├── practice.py
├── training_desk.py
│
└── tests/
    ├── test_practice.py
    ├── test_training_desk.py
    └── test_workbook_edge_cases.py
```

## Requirements

- Python 3.10 or later recommended
- Python standard library
- No external packages required for the implemented tasks and tests

## Running the Tests

Open a terminal in the project directory:

```powershell
python -m unittest discover -s tests -v
```

The test suite covers both the individual practical implementations and the Training Help Desk application.

### Latest Test Results

| Test file | Tests |
|---|---:|
| test_practice.py | 43 |
| test_training_desk.py | 16 |
| test_workbook_edge_cases.py | 27 |
| **Total** | **86** |

Latest verified result: **86 tests passed, 0 failures.**
