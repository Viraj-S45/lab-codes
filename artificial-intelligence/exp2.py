from collections import defaultdict

# Jug capacities and the target amount
jug1, jug2, aim = 4, 3, 2

# To keep track of visited states
visited = defaultdict(lambda: False)

def waterJugSolver(amt1, amt2):
    # Check if the goal is achieved
    if (amt1 == aim and amt2 == 0) or (amt2 == aim and amt1 == 0):
        print(amt1, amt2)
        return True

    # If the current state hasn't been visited yet
    if not visited[(amt1, amt2)]:
        print(amt1, amt2)
        visited[(amt1, amt2)] = True

        # Try all possible operations
        return (
            waterJugSolver(0, amt2) or                  # Empty Jug1
            waterJugSolver(amt1, 0) or                  # Empty Jug2
            waterJugSolver(jug1, amt2) or               # Fill Jug1
            waterJugSolver(amt1, jug2) or               # Fill Jug2
            waterJugSolver(amt1 + min(amt2, (jug1-amt1)),  # Pour Jug2 to Jug1
            amt2 - min(amt2, (jug1-amt1))) or
            waterJugSolver(amt1 - min(amt1, (jug2-amt2)),  # Pour Jug1 to Jug2
            amt2 + min(amt1, (jug2-amt2)))
        )
    else:
        return False

print("Steps: ")
waterJugSolver(0, 0)