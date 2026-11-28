from collections import deque
import heapq


def get_neighbors(pos, maze):
    row, col = pos
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]):
            if maze[new_row][new_col] != 1:
                neighbors.append((new_row, new_col))

    return neighbors


def bfs(start, goal, maze):
    queue = deque([(start, [start])])
    visited = set()
    explored = []

    while queue:
        current, path = queue.popleft()

        if current in visited:
            continue

        visited.add(current)
        explored.append(current)

        if current == goal:
            return {
                "path": path,
                "explored": explored,
                "algorithm": "BFS"
            }

        for neighbor in get_neighbors(current, maze):
            queue.append((neighbor, path + [neighbor]))

    return {"path": [], "explored": explored, "algorithm": "BFS"}


def dfs(start, goal, maze):
    stack = [(start, [start])]
    visited = set()
    explored = []

    while stack:
        current, path = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        explored.append(current)

        if current == goal:
            return {
                "path": path,
                "explored": explored,
                "algorithm": "DFS"
            }

        for neighbor in get_neighbors(current, maze):
            stack.append((neighbor, path + [neighbor]))

    return {"path": [], "explored": explored, "algorithm": "DFS"}


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(start, goal, maze):
    open_list = []
    heapq.heappush(open_list, (0, start, [start]))

    visited = set()
    explored = []

    while open_list:
        cost, current, path = heapq.heappop(open_list)

        if current in visited:
            continue

        visited.add(current)
        explored.append(current)

        if current == goal:
            return {
                "path": path,
                "explored": explored,
                "algorithm": "A*"
            }

        for neighbor in get_neighbors(current, maze):
            new_cost = len(path) + heuristic(neighbor, goal)
            heapq.heappush(open_list, (new_cost, neighbor, path + [neighbor]))

    return {"path": [], "explored": explored, "algorithm": "A*"}