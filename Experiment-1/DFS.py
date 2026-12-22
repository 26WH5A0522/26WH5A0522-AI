maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]

rows = 5
cols = 5

start = (0, 0)
goal = (4, 4)

visited = set()
path = []
shortest = []

def dfs(x, y):

    global shortest

    # Check boundaries and obstacles
    if x < 0 or x >= rows or y < 0 or y >= cols:
        return

    if maze[x][y] == 1 or (x, y) in visited:
        return

    visited.add((x, y))
    path.append((x, y))

    # Goal reached
    if (x, y) == goal:
        if not shortest or len(path) < len(shortest):
            shortest = path.copy()

    else:
        # Explore four directions
        dfs(x + 1, y)  # Down
        dfs(x - 1, y)  # Up
        dfs(x, y + 1)  # Right
        dfs(x, y - 1)  # Left

    # Backtracking
    path.pop()
    visited.remove((x, y))


dfs(0, 0)

if shortest:
    print("Shortest Path:")
    print(shortest)
    print("Shortest Distance:", len(shortest) - 1)
else:
    print("No path found")

