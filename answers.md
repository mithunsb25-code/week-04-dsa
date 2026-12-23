# Week 4 – Data Structures and Algorithms

## Section 1 – Theory Answers



### T01. Singly Linked Lists



**Question:**



Draw the head, tail and next links for A → B → C. Give the worst-case time complexity for:

1. Appending a node when a tail reference is available.

2. Finding node C by value.

3. Deleting the tail node.



Explain why the complexities are different.



**Answer:**



A singly linked list contains nodes connected through `next` references.



```text

head                         tail

 ↓                            ↓

[A | next] → [B | next] → [C | None]

```



- `head` points to the first node, A.

- `tail` points to the last node, C.

- Each node points to the next node.

- The last node points to `None`.



| Operation | Time complexity | Explanation |

|---|---|---|

| Append with tail reference | O(1) | The new node can be attached directly using the tail reference. |

| Find C by value | O(n) | Nodes may need to be checked one by one. |

| Delete tail | O(n) | We must find the node before the tail because a singly linked list has no previous reference. |



The operations have different complexities because appending can use the existing tail reference directly, while searching and deleting the tail require traversal.



### T02. Reversing a Singly Linked List



**Question:**



Show the three references used during an in-place reversal of a singly linked list. What goes wrong if you overwrite the current node's `next` reference before saving it?



**Answer:**



Three references are used:



1. `previous` – points to the previous node.

2. `current` – points to the node being processed.

3. `next_node` – temporarily saves the next node.



Example:



```text

Before:

A → B → C → None



After:

None ← A ← B ← C

```



Python implementation:



```python

def reverse_singly(head):

    previous = None

    current = head



    while current is not None:

        next_node = current.next

        current.next = previous

        previous = current

        current = next_node



    return previous

```



We must save `current.next` before changing it. Otherwise, the reference to the remaining part of the list is lost, and we cannot continue traversing it.



**Complexity:**

- Time: O(n), because every node is processed once.

- Auxiliary space: O(1), because only three references are used.



### T03. Removing a Node from a Doubly Linked List



**Question:**



Remove B from A ⇄ B ⇄ C. Give the two neighbour assignments and head/tail boundary conditions. How does having a reference to B change the removal cost?



**Answer:**



Initially:



```text

A ⇄ B ⇄ C

```



To remove B, reconnect A and C:



```python

B.prev.next = B.next

B.next.prev = B.prev

```



After removal:



```text

A ⇄ C

```



The removed node can also have its links cleared:



```python

B.prev = None

B.next = None

```



**Boundary conditions:**



- If B is the head, update `head` to B's next node.

- If B is the tail, update `tail` to B's previous node.

- If B is the only node, both `head` and `tail` become `None`.



**Complexity:**

- With a direct reference to B: O(1).

- Without a direct reference: O(n) in the worst case, because we must search for B first.



### T04. LRU Cache Using a Doubly Linked List



**Question:**



An LRU cache has a capacity of 2 and receives these operations:



```python

put(A)

put(B)

get(A)

put(C)

```



1. Which key is evicted?

2. How do a doubly linked list and a hash table work together to implement an LRU cache efficiently?



**Answer:**



After `put(A)` and `put(B)`:



```text

Least Recently Used       Most Recently Used

       A  ⇄  B

```



After `get(A)`, A becomes the most recently used:



```text

Least Recently Used       Most Recently Used

       B  ⇄  A

```



When `put(C)` is executed, the cache is full. Therefore, B is evicted.



Final cache:



```text

Least Recently Used       Most Recently Used

       A  ⇄  C

```



**How the structures work together:**



1. The hash table (dictionary) finds a key's node quickly in O(1) average time.

2. The doubly linked list maintains the usage order.

3. When a key is accessed, its node moves to the most recently used position.

4. When the cache is full, the least recently used node is removed from the head.



**Complexity:**

- `get()`: O(1) average time.

- `put()`: O(1) average time.



### T05. Circular and Cyclic Linked Lists



**Question:**



1. Draw a three-node intentional circular linked list (ring).

2. Draw a four-node linked list whose tail links back to the second node.

3. Explain where the cycle starts in each structure and how to visit an intentional ring exactly once.



**Answer:**



**1. Three-node intentional circular linked list:**



```text

    ┌─────────────────┐

    ↓                 │

   A → B → C ─────────┘

```



The last node C points back to A, which is the head. The cycle starts at A.



**2. Four-node linked list with a cycle beginning at the second node:**



```text

A → B → C → D

    ↑       │

    └───────┘

```



The last node D points back to B. Therefore, B is the cycle entry point.



**3. Visiting an intentional ring exactly once:**



Start at the head and follow the `next` references. Stop when the traversal returns to the starting node.



Example:



```python

def visit_ring(head):

    if head is None:

        return []



    result = []

    current = head



    while True:

        result.append(current.value)

        current = current.next



        if current is head:

            break



    return result

```



**Complexity:**

- Time: O(n), because each node is visited once.

- Auxiliary space: O(n) for the result list. The traversal itself uses O(1) auxiliary space.



### T06. Detecting Cycles in Linked Lists



**Question:**



Compare a visited-node set and Floyd's slow/fast pointer algorithm for detecting a cycle in a linked list.



Explain:

1. How each method works.

2. Their time complexity.

3. Their auxiliary space complexity.

4. Why repeated node values cannot establish that a linked list contains a cycle.



**Answer:**



There are two common methods for detecting cycles in a linked list.



**1. Visited-node set**



This method stores references to nodes that have already been visited.



```python

def has_cycle_set(head):

    visited = set()

    current = head



    while current is not None:

        if current in visited:

            return True



        visited.add(current)

        current = current.next



    return False

```



If the same node reference is encountered again, a cycle exists. If traversal reaches `None`, there is no cycle.



**2. Floyd's slow/fast pointer algorithm**



This method uses two pointers:



- `slow` moves one node at a time.

- `fast` moves two nodes at a time.



If both pointers meet, a cycle exists. If the fast pointer reaches `None`, there is no cycle.



```python

def has_cycle_floyd(head):

    slow = head

    fast = head



    while fast is not None and fast.next is not None:

        slow = slow.next

        fast = fast.next.next



        if slow is fast:

            return True



    return False

```



**Complexity comparison:**



| Method | Time complexity | Auxiliary space |

|---|---|---|

| Visited-node set | O(n) | O(n) |

| Floyd's algorithm | O(n) | O(1) |



**Why repeated values do not prove a cycle:**



A linked list can contain different nodes with the same value.



For example:



```text

10 → 20 → 10 → None

```



This is not a cycle because the second node containing 10 is a different node, and the list ends at `None`.



A cycle exists only when a node's `next` reference points back to a previously visited node.



### T07. Hash Tables and Collision Handling



**Question:**



A hash table has four buckets and uses the bucket rule:



\[

index = key \\bmod 4

]



Insert the keys 1, 5 and 9.



1. Show where each key is stored using separate chaining.

2. Explain how to find key 5.

3. Explain why inserting key 5 again updates its own entry instead of creating a duplicate.



**Answer:**



**1. Insert the keys into the hash table.**



Calculate the bucket index for each key using the hash function:



- Key 1: \\(1 \\bmod 4 = 1\\)

- Key 5: \\(5 \\bmod 4 = 1\\)

- Key 9: \\(9 \\bmod 4 = 1\\)



All three keys map to bucket 1. This is called a **collision**.



The hash table using separate chaining looks like this:



```text

Bucket 0: Empty



Bucket 1: [1] → [5] → [9]



Bucket 2: Empty



Bucket 3: Empty

```



Separate chaining handles collisions by storing multiple entries in the same bucket using a chain.



**2. Finding key 5.**



To find key 5:



1. Calculate its bucket index: `5 % 4 = 1`.

2. Access bucket 1 directly.

3. Traverse the chain.

4. Compare the keys until key 5 is found.



**3. Inserting key 5 again.**



Before inserting a new entry, the hash table checks whether the key already exists in its bucket chain.



Since key 5 already exists, its associated value is updated instead of creating another entry with the same key.



This prevents duplicate keys.



**Complexity:**



| Operation | Average time | Worst-case time |

|---|---:|---:|

| Insertion | O(1) | O(n) |

| Searching | O(1) | O(n) |

| Updating | O(1) | O(n) |



The worst case occurs when many keys are stored in the same bucket and the entire chain must be traversed.



### T08. Hash Table Load Factor and Resizing



**Question:**



A hash table has three entries in four buckets and doubles its capacity when a new insertion would exceed a load factor of 0.75.



1. Give the load factor before and after the next new insertion.

2. Explain rehashing.

3. Explain lookup cost.



**Answer:**



**1. Calculate the load factor.**



The load factor measures how full a hash table is.



Formula:



\[

\\text{Load Factor} =

\\frac{\\text{Number of Entries}}{\\text{Number of Buckets}}

]



Initially:

- Number of entries = 3

- Number of buckets = 4



\[

\\text{Load Factor} = \\frac{3}{4} = 0.75

]



The next new insertion would increase the entries to 4:



\[

\\text{Load Factor} = \\frac{4}{4} = 1.0

]



Since 1.0 exceeds the maximum load factor of 0.75, the hash table doubles its capacity before inserting the new entry.



New capacity:



\[

4 \\times 2 = 8

]



After inserting the new entry:



\[

\\text{Load Factor} = \\frac{4}{8} = 0.5

]



Therefore:



| Stage | Entries | Buckets | Load factor |

|---|---:|---:|---:|

| Before insertion | 3 | 4 | 0.75 |

| Before resizing, after proposed insertion | 4 | 4 | 1.0 |

| After resizing and insertion | 4 | 8 | 0.5 |



**2. Explain rehashing.**



Rehashing means creating a larger bucket array and redistributing all existing entries using the new capacity.



For example, when capacity increases from 4 to 8, the bucket index is recalculated using:



```python

index = key % 8

```



The entries are moved into their new bucket positions.



**3. Explain lookup cost.**



- Average lookup: O(1), because the hash function usually provides direct access to a bucket.

- Worst-case lookup: O(n), when many keys collide in the same bucket.

- Rehashing: O(n), because existing entries must be redistributed.



Although resizing takes O(n), insertion has an amortized time complexity of O(1) over many operations.



### T09. Stack Operations (LIFO)



**Question:**



Trace the following operations on an initially empty stack:



```python

push(A)

push(B)

pop()

push(C)

peek()

pop()

```



1. Show the stack after each operation.

2. Identify the values returned by `pop()` and `peek()`.

3. Explain why a stack follows the LIFO principle.



**Answer:**



A stack is a linear data structure that follows **LIFO (Last In, First Out)**. The last item inserted is the first item removed.



**1. Trace each operation.**



| Operation | Stack (bottom → top) |

|---|---|

| Initially empty | `[]` |

| `push(A)` | `[A]` |

| `push(B)` | `[A, B]` |

| `pop()` | `[A]` |

| `push(C)` | `[A, C]` |

| `peek()` | `[A, C]` |

| `pop()` | `[A]` |



**2. Returned values:**



- First `pop()` returns `B`.

- `peek()` returns `C` without removing it.

- Second `pop()` returns `C`.



Final stack:



```text

Top

 ↓

[A]

```



**3. Explain LIFO.**



LIFO means the last item added to the stack is the first item removed.



For example, A is pushed first and B is pushed second. Therefore, B is removed first.



**Complexity:**



| Operation | Time complexity |

|---|---|

| Push | O(1) amortized |

| Pop | O(1) |

| Peek | O(1) |



A Python list can implement a stack efficiently using `append()` for push and `pop()` for removal from the end.



### T10. Bracket Matching Using a Stack



**Question:**



Why is a stack suitable for checking whether brackets are balanced? Give an example of an invalid string that has equal numbers of opening and closing brackets for every bracket type. Explain why Python list append is amortized O(1).



**Answer:**



A stack is suitable for bracket matching because it follows the **LIFO (Last In, First Out)** principle.



The most recently opened bracket must be the first bracket to be closed.



**1. How bracket matching works:**



- When an opening bracket `(`, `[`, or `{` is encountered, push it onto the stack.

- When a closing bracket `)`, `]`, or `}` is encountered, check the top of the stack.

- If the brackets match, pop the opening bracket.

- If they do not match, the string is invalid.

- At the end, the stack must be empty for the string to be balanced.



**2. Invalid string with equal opening and closing counts:**



```text

([)]

```



Opening and closing counts:



| Bracket type | Opening | Closing |

|---|---:|---:|

| `()` | 1 | 1 |

| `[]` | 1 | 1 |

| `{}` | 0 | 0 |



Although the counts are equal, the brackets are incorrectly nested.



When `)` is encountered, the top of the stack is `[`, so the brackets do not match.



Therefore, `([)]` is invalid.



**3. Why is Python list append amortized O(1)?**



Python lists dynamically allocate extra capacity to accommodate new elements.



Most `append()` operations take O(1) time because an element is added to the available space.



Occasionally, when the allocated capacity is full, Python must allocate a larger array and copy existing elements. This takes O(n) time.



However, these expensive resizing operations happen infrequently. Across many append operations, the average cost per append is O(1) amortized.



**Complexity:**



For checking a string of length n:



- Time: O(n), because each character is processed once.

- Auxiliary space: O(n) in the worst case, because the stack may store all opening brackets.



### T11. Queue Operations (FIFO)



**Question:**



Trace the following operations on an initially empty queue:



```python

enqueue(A)

enqueue(B)

dequeue()

enqueue(C)

peek()

dequeue()

```



1. Show the queue after each operation.

2. Identify the values returned by `dequeue()` and `peek()`.

3. Explain why a queue follows the FIFO principle.



**Answer:**



A queue is a linear data structure that follows **FIFO (First In, First Out)**. The first item inserted is the first item removed.



**1. Trace each operation.**



| Operation | Queue (front → rear) |

|---|---|

| Initially empty | `[]` |

| `enqueue(A)` | `[A]` |

| `enqueue(B)` | `[A, B]` |

| `dequeue()` | `[B]` |

| `enqueue(C)` | `[B, C]` |

| `peek()` | `[B, C]` |

| `dequeue()` | `[C]` |



**2. Returned values:**



- First `dequeue()` returns `A`.

- `peek()` returns `B` without removing it.

- Second `dequeue()` returns `B`.



Final queue:



```text

Front → [C] ← Rear

```



**3. Explain FIFO.**



FIFO means the first item added to the queue is the first item removed.



For example, A is enqueued before B, so A is dequeued before B.



Queues are useful for managing tasks in order, such as print jobs and customer service requests.



**Complexity:**



| Operation | Time complexity |

|---|---|

| Enqueue using `deque` | O(1) |

| Dequeue using `deque` | O(1) |

| Peek at front | O(1) |



Python's `collections.deque` provides efficient queue operations using `append()` and `popleft()`.



### T12. Queue Implementations and Circular Buffers



**Question:**



Compare removing an item from the front of a Python list with using `deque.popleft()`. In a fixed-size ring queue, explain how a count distinguishes a full queue from an empty queue when the positions coincide.



**Answer:**



**1. Removing an item from the front of a Python list**



Python lists store elements in a contiguous array.



When we remove the first element using:



```python

items.pop(0)

```



all remaining elements must shift one position to the left to fill the empty space.



For example:



```text

Before:

[A, B, C, D]



After pop(0):

[B, C, D]

```



This shifting makes removing the first element O(n) in the worst case.



**2. Using `deque.popleft()`**



Python's `collections.deque` is designed for efficient insertion and removal at both ends.



```python

from collections import deque



items = deque(["A", "B", "C", "D"])



items.popleft()

```



Result:



```text

deque(['B', 'C', 'D'])

```



Unlike a Python list, `deque.popleft()` does not require shifting all remaining elements.



**Complexity comparison:**



| Operation | Time complexity |

|---|---|

| Python list `pop(0)` | O(n) |

| Deque `popleft()` | O(1) |



**3. How count distinguishes a full queue from an empty queue in a fixed-size ring queue**



A ring queue uses a fixed-size array and circular indexing.



When the rear reaches the end of the array, it wraps around to the beginning using modulo arithmetic.



For example, with capacity 4:



```text

Index:  0    1    2    3

       [A]  [B]  [C]  [D]

```



After enough enqueue and dequeue operations, the front and rear positions can coincide.



However, the same positions can represent either an empty queue or a full queue.



A `count` variable solves this problem.



- If `count == 0`, the queue is empty.

- If `count == capacity`, the queue is full.

- Otherwise, the queue contains `count` elements.



Example:



```python

capacity = 4

count = 0



# Empty queue

count == 0



# Full queue

count == capacity

```



**Complexity:**



| Operation | Time complexity |

|---|---|

| Enqueue | O(1) |

| Dequeue | O(1) |

| Peek | O(1) |



A fixed-size ring queue provides O(1) operations because it uses circular indexing and does not shift elements.





# Section 2 – Practical Programming Tasks (P01–P18)

### P01. Singly Linked List



**Question:**



Implement a singly linked list using an `SNode` class with `value` and `next_node` attributes.



Implement the following functions:



1. `make_singly(items)` – create a singly linked list from the given items and return its head.

2. `values(head)` – traverse the linked list and return its values as a Python list.



**Answer:**



Implemented in `practice.py`.



- `SNode` stores a value and a reference to the next node.

- `make_singly(items)` creates nodes and connects them using `next_node`. A `tail` reference allows each new node to be appended directly.

- `values(head)` traverses the linked list and collects each node's value into a Python list.



**Example:**



```python

head = make_singly(["A", "B", "C"])

print(values(head))

```



**Output:**



```text

['A', 'B', 'C']

```



**Complexity Analysis:**



| Function | Time Complexity | Auxiliary Space |

|---|---|---|

| `make_singly(items)` | O(n) | O(1) auxiliary, O(n) for created nodes |

| `values(head)` | O(n) | O(n) for the returned list |



Here, `n` represents the number of items or nodes.



**Verification:** Successfully executed and produced the expected output.



### P02. Reverse a Singly Linked List



**Question:**



Implement `reverse_singly(head)` to reverse a singly linked list in place.



Requirements:



1. Reverse the links between the existing nodes.

2. Do not create new nodes.

3. Return the new head of the reversed linked list.

4. Preserve the identity of the original nodes.



**Answer:**



Implemented in `practice.py`.



```python

def reverse_singly(head):

    previous = None

    current = head



    while current is not None:

        next_node = current.next_node

        current.next_node = previous



        previous = current

        current = next_node



    return previous

```



**Explanation:**



- `previous` stores the previously processed node.

- `current` identifies the node being processed.

- `next_node` saves the next node before its link is reversed.

- The loop reverses each link until all nodes have been processed.

- `previous` becomes the new head and is returned.



**Example:**



Before reversing:



```text

[A] → [B] → [C] → None

```



After reversing:



```text

[C] → [B] → [A] → None

```



**Test:**



```python

head = make_singly(["A", "B", "C"])

reversed_head = reverse_singly(head)



print(values(reversed_head))

```



**Output:**



```text

['C', 'B', 'A']

```



**Complexity Analysis:**



| Complexity | Result | Explanation |

|---|---|---|

| Time | O(n) | Each node is processed once. |

| Auxiliary Space | O(1) | Only three reference variables are used. |



Here, `n` represents the number of nodes.



**Verification:** Successfully executed and produced the expected output.



### P03. Merge Two Sorted Singly Linked Lists



**Question:**



Implement `merge_sorted(left, right)` to merge two sorted singly linked lists into one sorted linked list.



Requirements:



1. Both input lists are sorted in ascending order.

2. Merge them into one sorted linked list.

3. Reuse the existing nodes; do not create new data nodes.

4. Preserve the original relative order of equal values (stable merge).

5. Return the head of the merged list.

6. Assume the input lists are disjoint and acyclic.



**Answer:**



Implemented in `practice.py` using a dummy node and a tail reference.



The function compares the current nodes of both lists, attaches the smaller node to the merged list, and advances the corresponding input reference. When one list is exhausted, the remaining nodes of the other list are attached directly.



Using `<=` ensures that nodes from the left list are selected first when values are equal, preserving stability.



**Example:**



Input:



```text

List 1: 1 → 3 → 5

List 2: 2 → 4 → 6

```



Output:



```text

1 → 2 → 3 → 4 → 5 → 6 → None

```



**Complexity Analysis:**



| Complexity | Result | Explanation |

|---|---|---|

| Time | O(n + m) | Each node is processed at most once. |

| Auxiliary Space | O(1) | Only a fixed number of references and one dummy node are used. |



Here, `n` and `m` represent the lengths of the two input lists.



**Verification:** The merged list is sorted, and the original data nodes are reused.



### P04. Doubly Linked List



**Question:**



Implement a doubly linked list node using a `DNode` class.



Requirements:



1. Each node must store a `value`.

2. Each node must have a `next` reference and a `prev` reference.

3. Implement `walk_doubly(start, backward=False)` to traverse the list.

4. When `backward=False`, traverse using `next`.

5. When `backward=True`, traverse using `prev`.

6. Return the visited values as a Python list.



**Answer:**



Implemented in `practice.py`.



```python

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

```



**Explanation:**



- `DNode` stores a value and two references.

- `next` points to the next node.

- `prev` points to the previous node.

- `walk_doubly()` uses the `backward` parameter to select the traversal direction.

- The function collects node values and returns them as a list.



**Example:**



```text

A ⇄ B ⇄ C

```



Forward traversal:



```python

print(walk_doubly(a))

```



Output:



```text

['A', 'B', 'C']

```



Backward traversal:



```python

print(walk_doubly(c, backward=True))

```



Output:



```text

['C', 'B', 'A']

```



**Complexity Analysis:**



| Complexity | Result | Explanation |

|---|---|---|

| Time | O(n) | Each node is visited once. |

| Auxiliary Space | O(n) | The result list stores all visited values. |



Here, `n` represents the number of nodes.



**Verification:** Successfully tested in both forward and backward directions.



### P05. Detach a Node from a Doubly Linked List



**Question:**



Implement `detach(head, tail, node)` to remove a given node from a doubly linked list.



Requirements:



1. Remove the specified node from the linked list.

2. Reconnect its previous and next nodes.

3. Update `head` if the first node is removed.

4. Update `tail` if the last node is removed.

5. Set the removed node's `prev` and `next` references to `None`.

6. Return the updated `head` and `tail`.

7. The operation must run in O(1) time, assuming a direct reference to the node is provided.



**Answer:**



Implemented in `practice.py`.



```python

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

```



**Explanation:**



- If the node has a previous node, its previous node is connected to its next node.

- Otherwise, the head is updated.

- If the node has a next node, its next node is connected to its previous node.

- Otherwise, the tail is updated.

- The removed node's links are cleared.

- The updated head and tail are returned.



**Example:**



Before:



```text

[A] ⇄ [B] ⇄ [C]

```



After detaching B:



```text

[A] ⇄ [C]

```



**Complexity Analysis:**



| Complexity | Result | Explanation |

|---|---|---|

| Time | O(1) | Only neighbouring references are updated. |

| Auxiliary Space | O(1) | A fixed number of references are used. |



**Verification:** The specified node is detached, neighbouring nodes are reconnected, and the head and tail are updated when necessary.



### P06. LRU Cache



**Question:**



Implement an `LRUCache(capacity)` class using a dictionary and a doubly linked list.



Requirements:



1. The cache must have a positive capacity.

2. `put(key, value)` inserts or updates a key.

3. `get(key)` returns the value and marks the key as most recently used.

4. If a key is missing, `get()` must raise `KeyError`.

5. When capacity is exceeded, evict the least recently used item.

6. Both `get()` and `put()` must run in O(1) average time.

7. An invalid capacity must raise `ValueError`.



**Answer:**



Implemented in `practice.py` using a dictionary and a doubly linked list.



- The dictionary provides direct access to cache nodes by key.

- The doubly linked list maintains usage order.

- The most recently used node is placed at the front.

- The least recently used node is located at the tail.

- When capacity is exceeded, the least recently used node is removed.

- A missing key raises `KeyError`.



**Example:**



```python

cache = LRUCache(2)



cache.put("A", 10)

cache.put("B", 20)



print(cache.get("A"))



cache.put("C", 30)



print("B evicted:", "B" not in cache.cache)

```



**Output:**



```text

10

B evicted: True

```



**Complexity Analysis:**



| Operation | Average Time Complexity |

|---|---|

| `get()` | O(1) |

| `put()` | O(1) |

| Eviction | O(1) |



Auxiliary Space: O(capacity), because the dictionary and linked list store at most the cache capacity of entries, plus two sentinel nodes.



**Verification:** The cache correctly updates usage order and evicts the least recently used item when capacity is exceeded.



### P07. Circular Linked List and Round-Robin Traversal



**Question:**



Implement the following functions:



1. `make_ring(items)` – create a circular singly linked list from the given items.

2. `round_robin(start, steps)` – traverse the circular list for the specified number of steps and return the visited values.



**Requirements:**



- The last node must point back to the first node.

- An empty input must return `None` from `make_ring()`.

- An empty list must produce `[]` from `round_robin()`.

- `steps` must be non-negative.

- Use the existing `SNode` class.

- Do not create an infinite traversal.



**Answer:**



Implemented in `practice.py`.



`make_ring(items)` creates nodes using the existing `SNode` class and connects the last node back to the head.



`round_robin(start, steps)` visits exactly the requested number of nodes, stopping early if the starting reference is `None`.



**Example:**



```python

ring = make_ring(["A", "B", "C"])



print(round_robin(ring, 7))

print(round_robin(None, 5))

```



**Output:**



```text

['A', 'B', 'C', 'A', 'B', 'C', 'A']

[]

```



**Complexity Analysis:**



| Function | Time Complexity | Auxiliary Space |

|---|---|---|

| `make_ring(items)` | O(n) | O(n) for created nodes |

| `round_robin(start, steps)` | O(k) | O(k) for the returned list |



Here, `n` represents the number of input items and `k` is the number of nodes visited, up to `steps`.



**Verification:** The circular structure correctly returns to its head, and traversal stops after the requested number of steps.



### P08. Detect a Cycle in a Linked List



**Question:**



Implement `cycle_entry(head)` using Floyd's Cycle Detection Algorithm (Tortoise and Hare).



Requirements:



1. Detect whether a linked list contains a cycle.

2. Return the node where the cycle begins.

3. Return `None` if there is no cycle.

4. Compare node identity, not node values.

5. Use O(1) auxiliary space.



**Answer:**



Implemented in `practice.py` using Floyd's Cycle Detection Algorithm.



The algorithm uses two references:



- `slow` moves one node at a time.

- `fast` moves two nodes at a time.



If the references meet, a cycle exists. One reference is then reset to the head. Both references move one node at a time until they meet again at the cycle entry.



The implementation uses `is` to compare node identity rather than comparing values.



**Example:**



```text

A → B → C → D

    ↑       ↓

    └───────┘

```



The cycle begins at node B.



**Expected result:**



```text

Cycle entry: B

No cycle: None

```



**Complexity Analysis:**



| Complexity | Result | Explanation |

|---|---|---|

| Time | O(n) | The slow and fast references traverse the list in linear time. |

| Auxiliary Space | O(1) | Only a fixed number of node references are used. |



Here, `n` represents the number of nodes in the linked structure.



**Verification:** Successfully detects a cycle, identifies its entry node, and returns `None` for a list without a cycle.



### P09. Break a Cycle in a Linked List



**Question:**



Implement `break_cycle(head)` to detect and remove a cycle in a singly linked list.



Requirements:



1. Use O(1) auxiliary space.

2. Return the cycle length.

3. If no cycle exists, return `0`.

4. Remove only the link that closes the cycle.

5. Preserve the original first-visit order of nodes.

6. Do not create new nodes.



**Answer:**



Implemented in `practice.py` using the existing `cycle_entry()` function.



The function first identifies the cycle entry. It then counts the nodes in the cycle and finds the final node whose `next_node` points back to the entry. That link is changed to `None`, removing the cycle without creating or deleting nodes.



**Example:**



Before:



```text

A → B → C → D

    ↑       ↓

    └───────┘

```



After:



```text

A → B → C → D → None

```



**Expected output:**



```text

Cycle length: 3

After breaking: ['A', 'B', 'C', 'D']

No-cycle result: 0

```



**Complexity Analysis:**



| Complexity | Result | Explanation |

|---|---|---|

| Time | O(n) | Cycle detection, counting, and locating the closing link each take linear time. |

| Auxiliary Space | O(1) | Only a fixed number of node references are used. |



Here, `n` represents the number of nodes in the linked structure.



**Verification:** The cycle is removed, its length is returned, and the original node order is preserved.



### P10. Word Frequency Counter Using a Dictionary



**Question:**



Implement `tally(words)` to count the frequency of each word using a Python dictionary.



Requirements:



1. Accept an iterable of words.

2. Count how many times each word appears.

3. Use a dictionary for storing counts.

4. Treat uppercase and lowercase words as different values (case-sensitive).

5. Return the dictionary of word frequencies.



**Answer:**



Implemented in `practice.py` using a Python dictionary.



The function iterates through the input words. If a word already exists in the dictionary, its count is increased by one. Otherwise, the word is added with an initial count of one.



**Example:**



```python

words = ["apple", "banana", "apple", "orange", "banana", "apple"]



print(tally(words))

```



**Output:**



```python

{

    "apple": 3,

    "banana": 2,

    "orange": 1

}

```



**Complexity Analysis:**



| Complexity | Result | Explanation |

|---|---|---|

| Time | O(n) average | Each word is processed once, with average O(1) dictionary operations. |

| Auxiliary Space | O(k) | The dictionary stores each unique word. |



Here, `n` represents the number of input words and `k` represents the number of unique words.



**Verification:** Successfully counts repeated words and preserves case sensitivity.



### P11. Chained Hash Map



**Question:**



Implement a `ChainedMap` class using separate chaining to handle hash collisions.



Requirements:



1. Use exactly 4 buckets initially.

2. Calculate bucket positions using `hash(key) % capacity`.

3. Store collisions in chains within each bucket.

4. Keep `capacity` read-only.

5. Implement `put(key, value)`, `get(key)`, `delete(key)`, and `len(map)`.

6. Allow `None` as a valid stored value.

7. Raise `KeyError` when `get` or `delete` receives a missing key.



**Answer:**



Implemented `ChainedMap` using a list of four buckets. Each bucket contains key-value pairs. When multiple keys map to the same bucket, their pairs are stored in the same list.



The `put()` method inserts or updates entries. The `get()` method retrieves values, and `delete()` removes entries. The `capacity` property exposes the bucket count without allowing direct assignment. The `__len__()` method returns the number of stored keys.



**Example:**



```python

m = ChainedMap()

m.put("apple", 10)

m.put("banana", None)

m.put("apple", 20)



print(m.get("apple"))

print(m.get("banana"))

print(len(m))



m.delete("apple")

print(len(m))

```



**Output:**



```text

20

None

2

1

```



**Complexity Analysis:**



Let `n` be the number of stored keys and `b` the number of buckets.



| Operation | Average Time | Worst-case Time |

|---|---:|---:|

| `put()` | O(1) | O(n) |

| `get()` | O(1) | O(n) |

| `delete()` | O(1) | O(n) |

| `len()` | O(1) | O(1) |



Auxiliary space: O(n + b), for the buckets and stored key-value pairs.



**Verification:** Test insertion, updating, collision handling, `None` values, lookup, deletion, and length.

### P12. Growing Hash Map

**Question:**

Implement `GrowingMap` as a subclass of `ChainedMap`. The map must automatically double its capacity when a new insertion would cause the load factor to exceed `0.75`.

Rehash all existing keys when resizing. Updating an existing key must not trigger resizing.

**Answer:**

`GrowingMap` extends `ChainedMap` and adds automatic resizing.

It uses the following approach:

1. Calculate the load factor that would result from inserting a new key.
2. If the load factor exceeds `0.75`, double the capacity.
3. Rehash all existing key-value pairs into the new buckets.
4. Insert the new key-value pair.
5. If the key already exists, update its value without resizing.

**Implementation:**

The `GrowingMap` class uses `_resize()` to double the capacity and redistribute existing entries.

Its `put()` method checks whether the key already exists before deciding whether resizing is necessary. This also preserves mappings whose values are `None`.

**Example:**

```python
data = GrowingMap()

data.put("A", 10)
data.put("B", None)
data.put("C", 30)

print(data.capacity)  # 4

data.put("D", 40)

print(data.capacity)  # 8
print(len(data))      # 4

print(data.get("A"))  # 10
print(data.get("B"))  # None
print(data.get("C"))  # 30
print(data.get("D"))  # 40
```

**Explanation:**

Initially, the map has four buckets and three entries.

The load factor after the fourth insertion would be:

[
\frac{3+1}{4} = 1.0
]

Since `1.0` exceeds `0.75`, the map doubles its capacity from four to eight.

All existing entries are rehashed so that they are placed in the correct new buckets.

Updating an existing key does not increase the number of entries, so it does not trigger resizing.

The implementation maintains efficient average-case lookup and insertion through resizing and rehashing.

**Complexity Analysis:**

Let `n` be the number of stored key-value pairs and `b` be the number of buckets.

| Operation | Expected / Amortized Time | Worst-case Time | Auxiliary Space |
|---|---:|---:|---:|
| `get(key)` | O(1) | O(n) | O(1) |
| `delete(key)` | O(1) | O(n) | O(1) |
| `put()` for an existing key | O(1) | O(n) | O(1) |
| `put()` for a new key, without resizing | O(1) | O(n) | O(1) |
| `put()` that triggers resizing | O(n) | O(n) | O(n + b) during rehashing |
| `put()` for a new key, amortized over insertions | O(1) | O(n) for an individual insertion | O(1) per insertion, excluding stored table space |

A resize doubles the bucket count and rehashes every existing key, so that individual insertion takes O(n) time and temporarily needs O(n + b) additional space for the new buckets and redistributed entries. Because capacity grows geometrically, the cost of resizing is spread across many insertions, giving new-key insertion an expected amortized O(1) time under ordinary hash distribution. Separate chaining can still require O(n) time when many keys collide in one bucket.

The complete table stores O(n + b) space for its entries and buckets. The auxiliary space for ordinary lookup, update, or deletion is O(1); resizing temporarily requires O(n + b) additional space.

### P13. Reverse a String Using a Stack

**Question:**

Implement `reverse_text(text)` using a Python list as a stack.

Requirements:

1. Accept a string as input.
2. Use a list as a LIFO stack.
3. Push each character onto the stack.
4. Pop characters to construct the reversed string.
5. Return the reversed string.
6. Do not use slicing or the built-in `reversed()` function.

**Answer:**

Implemented `reverse_text()` using a Python list as a stack.

Each character is pushed onto the stack using `append()`. Characters are then removed using `pop()`, which returns them in reverse insertion order. The popped characters are combined to create the reversed string.

**Example:**

```python
print(reverse_text("PYTHON"))
```

**Output:**

```text
NOHTYP
```

**Complexity Analysis:**

| Complexity | Result |
|---|---|
| Time | O(n) |
| Auxiliary Space | O(n) |

Here, `n` represents the number of characters in the input string.

**Verification:** Successfully reverses normal strings, strings containing spaces, and empty strings using stack operations.

### P14. Balanced Brackets Using a Stack

**Question:**

Implement `balanced(text)` using a stack to determine whether brackets are properly balanced.

Requirements:

1. Support `()`, `[]`, and `{}`.
2. Use a list as a stack.
3. Ignore all characters other than brackets.
4. Return `True` if all brackets are correctly matched and nested.
5. Return `False` if brackets are mismatched, incorrectly nested, or incomplete.

**Answer:**

Implemented `balanced()` using a Python list as a stack.

Opening brackets are pushed onto the stack. When a closing bracket is encountered, the function checks whether the most recently opened bracket matches it. A mismatch or an unmatched closing bracket returns `False`.

At the end, the function returns `True` only when the stack is empty.

**Example:**

```python
print(balanced("{[()]}"))
print(balanced("([)]"))
```

**Output:**

```text
True
False
```

**Complexity Analysis:**

| Complexity | Result |
|---|---|
| Time | O(n) |
| Auxiliary Space | O(n) |

Here, `n` represents the number of characters in the input string.

**Verification:** Tested correctly nested brackets, mismatched brackets, incomplete brackets, and text containing no brackets.

### P15. Minimum Stack (MinStack)

**Question:**

Implement a `MinStack` class supporting `push()`, `pop()`, `peek()`, and `minimum()`.

Requirements:

1. All operations must run in O(1) time.
2. `minimum()` returns the smallest stack value.
3. Repeated minimum values must be handled correctly.
4. Empty-stack operations must raise `IndexError`.

**Answer:**

Implemented `MinStack` using two Python lists.

The first list stores all stack values. The second stores minimum values whenever a new minimum or repeated minimum is pushed.

When a value is popped, the minimum stack is also updated if that value equals the current minimum. This ensures that repeated minimum values are handled correctly.

**Example:**

```python
s = MinStack()
s.push(5)
s.push(3)
s.push(7)
s.push(3)

print(s.peek())
print(s.minimum())
print(s.pop())
print(s.minimum())
```

**Output:**

```text
3
3
3
3
```

**Complexity Analysis:**

| Operation | Time Complexity |
|---|---|
| `push()` | O(1) |
| `pop()` | O(1) |
| `peek()` | O(1) |
| `minimum()` | O(1) |

Auxiliary space: O(n), where `n` is the number of stored values.

**Verification:** Tested normal stack operations and repeated minimum values.

### P16. Serve Tickets Using a Deque

**Question:**

Implement `serve(tickets, count)` using Python's `collections.deque`.

Requirements:

1. Accept a collection of tickets and a serving count.
2. Use a deque as a FIFO queue.
3. Serve tickets from the front.
4. Return served and remaining tickets as two lists.
5. Do not modify the original input.
6. Handle zero tickets and zero serving count.
7. Raise `ValueError` for invalid serving counts.

**Answer:**

Implemented `serve()` using `collections.deque`.

The function creates a deque from the original tickets, then removes tickets from the front using `popleft()` until the requested number has been served or the queue is empty.

It returns the served tickets and remaining tickets as separate lists. The original input remains unchanged.

**Example:**

```python
tickets = ["T1", "T2", "T3", "T4"]
served, remaining = serve(tickets, 2)

print(served)
print(remaining)
```

**Output:**

```text
['T1', 'T2']
['T3', 'T4']
```

**Complexity Analysis:**

| Complexity | Result |
|---|---|
| Time | O(n + k) |
| Auxiliary Space | O(n) |

Here, `n` is the number of tickets and `k` is the number served. Queue construction and the returned lists require O(n) space.

**Verification:** Tested normal serving, zero serving count, and preservation of the original input.

### P17. Linked Queue

**Question:**

Implement a `LinkedQueue` class using singly linked nodes.

Requirements:

1. Use `SNode` nodes.
2. Maintain `head` and `tail` references.
3. Implement `enqueue()`, `dequeue()`, and `peek()`.
4. All three operations must run in O(1) time.
5. Support `None` as a valid queue value.
6. Raise `IndexError` when `dequeue()` or `peek()` is called on an empty queue.

**Answer:**

Implemented `LinkedQueue` using singly linked nodes.

The queue maintains `head` and `tail` references. New values are added at the tail using `enqueue()`. The front value is removed using `dequeue()`, while `peek()` returns the front value without removing it.

When the final element is removed, both `head` and `tail` are set to `None`.

**Example:**

```python
q = LinkedQueue()
q.enqueue("T1")
q.enqueue("T2")

print(q.peek())
print(q.dequeue())
print(q.dequeue())
```

**Output:**

```text
T1
T1
T2
```

**Complexity Analysis:**

| Operation | Time Complexity |
|---|---|
| `enqueue()` | O(1) |
| `dequeue()` | O(1) |
| `peek()` | O(1) |

Auxiliary space: O(n), where `n` is the number of elements stored.

**Verification:** Tested FIFO ordering, empty-queue state, and support for `None` as a valid value.

### P18. Ring Queue

**Question:**

Implement `RingQueue(capacity)` using a fixed-size Python list and circular indexing.

Requirements:
1. Capacity must be a positive integer.
2. Use a fixed-size list for storage.
3. Implement `enqueue(value)`, `dequeue()`, and `peek()`.
4. Use modulo arithmetic for circular indexing.
5. Raise `OverflowError` when the queue is full.
6. Raise `IndexError` when `dequeue()` or `peek()` is called on an empty queue.
7. Allow `None` as a valid stored value.
8. All operations must run in O(1) time.

**Answer:**

Implemented the `RingQueue` class in `practice.py`.

The queue uses:
- `data`: fixed-size list for storing values.
- `front`: index of the first queue element.
- `size`: number of elements currently stored.
- Modulo arithmetic (`%`) to wrap around the list when reaching its end.

**Implementation:**

```python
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
```

**Example:**

```python
from practice import RingQueue

q = RingQueue(3)

q.enqueue('A')
q.enqueue('B')
q.enqueue('C')

print("Peek:", q.peek())
print("Dequeue:", q.dequeue())

q.enqueue('D')

print("Dequeue:", q.dequeue())
print("Dequeue:", q.dequeue())
print("Dequeue:", q.dequeue())
```

**Output:**

```text
Peek: A
Dequeue: A
Dequeue: B
Dequeue: C
Dequeue: D
```

**Complexity Analysis:**

| Operation | Time Complexity |
|---|---|
| `enqueue()` | O(1) |
| `dequeue()` | O(1) |
| `peek()` | O(1) |

- **Auxiliary space:** O(1) per operation.
- **Total storage:** O(capacity), because the queue uses a fixed-size list.

**Verification:**

The implementation was tested successfully. It correctly:
- Inserts elements into the queue.
- Removes elements in FIFO order.
- Reuses freed positions through circular indexing.
- Returns the front element using `peek()`.


