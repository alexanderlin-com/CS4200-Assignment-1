import random
import heapq
import matplotlib.pyplot as plt

# ----------------------------
# Heuristic: count attacking pairs
# ----------------------------
def heuristic(state):
    h = 0
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            # same column
            if state[i] == state[j]:
                h += 1
            # same diagonal
            elif abs(state[i] - state[j]) == abs(i - j):
                h += 1
    return h

# ----------------------------
# Generate neighbor states
# ----------------------------
def get_neighbors(state):
    n = len(state)
    neighbors = []
    for row in range(n):
        for col in range(n):
            if state[row] != col:
                new_state = state.copy()
                new_state[row] = col
                neighbors.append(new_state)
    return neighbors

# ----------------------------
# Greedy Search (hill-climbing)
# ----------------------------
def greedy_search(initial_state):
    current = initial_state
    while True:
        neighbors = get_neighbors(current)
        best = min(neighbors, key=heuristic)
        if heuristic(best) >= heuristic(current):
            return current
        current = best

# ----------------------------
# A* Search
# ----------------------------
def a_star(initial_state):
    frontier = []
    heapq.heappush(frontier, (heuristic(initial_state), 0, initial_state))
    explored = set()

    while frontier:
        f, g, state = heapq.heappop(frontier)

        if heuristic(state) == 0:
            return state

        explored.add(tuple(state))

        for neighbor in get_neighbors(state):
            if tuple(neighbor) not in explored:
                g_new = g + 1
                f_new = g_new + heuristic(neighbor)
                heapq.heappush(frontier, (f_new, g_new, neighbor))

    return None

# ----------------------------
# ASCII Fallback Board
# ----------------------------
def print_board(state):
    for row in range(8):
        line = ""
        for col in range(8):
            if state[row] == col:
                line += " Q "
            else:
                line += " . "
        print(line)
    print()

# ----------------------------
# Matplotlib Visualization
# ----------------------------
def draw_board(state):
    fig, ax = plt.subplots()
    # draw squares
    for row in range(8):
        for col in range(8):
            color = "white" if (row + col) % 2 == 0 else "gray"
            ax.add_patch(plt.Rectangle((col, 7-row), 1, 1, facecolor=color))

    # draw queens
    for row in range(8):
        col = state[row]
        ax.text(col + 0.5, 7 - row + 0.5, "♛", ha="center", va="center", fontsize=24)

    ax.set_xlim(0, 8)
    ax.set_ylim(0, 8)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_aspect("equal")
    plt.show()

# ----------------------------
# Main Execution
# ----------------------------
if __name__ == "__main__":
    initial = [random.randint(0, 7) for _ in range(8)]
    print("Initial state:", initial, "Heuristic:", heuristic(initial))

    # Pick algorithm: greedy_search or a_star
    # solution = greedy_search(initial)
    solution = a_star(initial)

    if solution:
        print("Solution:", solution, "Heuristic:", heuristic(solution))
        print_board(solution)      # ASCII fallback
        draw_board(solution)       # Matplotlib visualization
    else:
        print("No solution found.")