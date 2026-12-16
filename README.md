# Water Jug Problem Using BFS

## 1. Introduction
The Water Jug Problem is a classic Artificial Intelligence problem used to demonstrate state space search. It involves two containers with fixed capacities and the objective of measuring an exact quantity of water.

## 2. Problem Statement
Consider two water jugs:
- Jug A capacity = 4 litres
- Jug B capacity = 3 litres
- Target quantity = 2 litres

The objective is to obtain exactly 2 litres of water using the available operations.

## 3. State Representation
Each state is represented as (A, B).

- A represents the amount of water in Jug A.
- B represents the amount of water in Jug B.

Initial State: (0, 0)

Goal State: A = 2 or B = 2

## 4. Possible Operations
1. Fill Jug A completely.
2. Fill Jug B completely.
3. Empty Jug A.
4. Empty Jug B.
5. Pour water from Jug A into Jug B.
6. Pour water from Jug B into Jug A.

## 5. Algorithm Used: Breadth First Search (BFS)
BFS explores the possible states level by level using a queue.

Steps:
1. Initialize both jugs with zero water.
2. Insert the initial state into the queue.
3. Remove the first state from the queue.
4. Check whether the target quantity is reached.
5. Generate all possible next states.
6. Add unvisited states to the queue.
7. Repeat until the goal is reached or no states remain.
8. Display the solution path.

## 6. Implementation
The problem is implemented in Python using:
- Collections deque for the BFS queue.
- Set for storing visited states.
- Lists for storing the solution path.

## 7. Sample Output
Solution Found!

Step 0: (0, 0)
Step 1: (0, 3)
Step 2: (3, 0)
Step 3: (3, 3)
Step 4: (4, 2)

Target quantity 2 litres achieved.

## 8. State Transitions

| Step | State | Operation |
|---|---|---|
| 0 | (0, 0) | Initial state |
| 1 | (0, 3) | Fill Jug B |
| 2 | (3, 0) | Pour B into A |
| 3 | (3, 3) | Fill Jug B |
| 4 | (4, 2) | Pour B into A |

## 9. Complexity Analysis
Let X and Y represent the capacities of the two jugs.

- Number of possible states = (X + 1) × (Y + 1)
- Time Complexity = O(X × Y)
- Space Complexity = O(X × Y)

## 10. Advantages
- BFS finds the shortest path in terms of operations.
- Avoids revisiting already explored states.
- Guarantees a solution when a reachable goal state exists.

## 11. Conclusion
The Water Jug Problem demonstrates the application of state space search using Breadth First Search. The algorithm explores different possible states and finds the shortest sequence of operations to achieve the required quantity of water.
