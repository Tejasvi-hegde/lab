import heapq
import numpy as np

# Goal state
GOAL = np.array([[1,2,3],
                 [8,0,4],
                 [7,6,5]])

# Node class
class Node:
    def __init__(self, state, parent, g):
        self.state = state
        self.parent = parent
        self.g = g  # path cost

    def __lt__(self, other):
        return False


# Manhattan distance heuristic
def heuristic(state):
    dist = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val != 0:
                x, y = np.where(GOAL == val)
                dist += abs(i - x[0]) + abs(j - y[0])
    return dist


# Find blank position
def find_blank(state):
    x, y = np.where(state == 0)
    return x[0], y[0]


# Generate next states
def get_moves(state):
    x, y = find_blank(state)
    moves = []
    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    for dx, dy in directions:
        nx, ny = x+dx, y+dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = state.copy()
            new_state[x,y], new_state[nx,ny] = new_state[nx,ny], new_state[x,y]
            moves.append(new_state)

    return moves


# A* Algorithm
def solve(start):
    OPEN = []
    CLOSED = set()

    start_node = Node(start, None, 0)
    f = heuristic(start)
    heapq.heappush(OPEN, (f, start_node))

    while OPEN:
        _, current = heapq.heappop(OPEN)

        if np.array_equal(current.state, GOAL):
            return current

        CLOSED.add(str(current.state))

        for move in get_moves(current.state):
            if str(move) not in CLOSED:
                child = Node(move, current, current.g + 1)
                f = child.g + heuristic(move)
                heapq.heappush(OPEN, (f, child))

    return None


# Print solution path
def print_path(node):
    path = []
    while node:
        path.append(node.state)
        node = node.parent

    path.reverse()
    for i, p in enumerate(path):
        print(f"Step {i}:")
        print(p)
        print()

    print("Total moves:", len(path)-1)


# Input
start = np.array([[2,8,1],
                  [0,4,3],
                  [7,6,5]])

result = solve(start)

if result:
    print_path(result)
else:
    print("No solution found")
