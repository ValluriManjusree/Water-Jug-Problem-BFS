
from collections import deque

def water_jug(cap_a, cap_b, target):

    # Initial state
    start = (0, 0)

    # BFS queue stores state and path
    queue = deque([(start, [start])])

    # Track visited states
    visited = {start}

    while queue:

        (a, b), path = queue.popleft()

        # Check goal state
        if a == target or b == target:
            print("Solution Found!")
            print("\nSequence of States:")

            for i, state in enumerate(path):
                print(f"Step {i}: {state}")

            print(f"\nTarget quantity {target} litres achieved.")
            return path

        # Generate possible next states
        operations = [
            (cap_a, b),  # Fill Jug A
            (a, cap_b),  # Fill Jug B
            (0, b),      # Empty Jug A
            (a, 0),      # Empty Jug B

            # Pour Jug A into Jug B
            (
                a - min(a, cap_b - b),
                b + min(a, cap_b - b)
            ),

            # Pour Jug B into Jug A
            (
                a + min(b, cap_a - a),
                b - min(b, cap_a - a)
            )
        ]

        # Explore unvisited states
        for next_state in operations:

            if next_state not in visited:
                visited.add(next_state)

                new_path = path + [next_state]

                queue.append((next_state, new_path))

    print("No solution exists.")
    return None


# Main program
if __name__ == "__main__":

    jug_a = 4
    jug_b = 3
    target = 2

    water_jug(jug_a, jug_b, target)
