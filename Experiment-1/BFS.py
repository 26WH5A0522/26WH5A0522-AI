from collections import deque

def bfs(maze, start, goal):

    rows = len(maze)
    cols = len(maze[0])

    # Up, Down, Left, Right
    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    queue = deque([(start, [start])])
    visited = {start}

    while queue:

        (x, y), path = queue.popleft()

        # Check if goal is reached
        if (x, y) == goal:
            return path

        # Check neighboring cells
        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            # Check valid movement
            if (0 <= nx < rows and
                0 <= ny < cols and
                maze[nx][ny] == 0 and
                (nx, ny) not in visited):

                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None


# Your Maze
maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

path = bfs(maze, start, goal)

if path:
    print("Shortest Path:", path)
    print("Path Length:", len(path) - 1)
else:
    print("No path found!")
