import heapq


def manhattan_distance(a, b):
    """
    Manhattan distance for 4-directional grid movement.

    a = (x1, y1)
    b = (x2, y2)
    """
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct_path(came_from, current):
    """
    Reconstructs path from start to goal using came_from dictionary.
    """
    path = [current]

    while current in came_from:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path


def astar(grid_map, start, goal):
    """
    Finds a path from start to goal using A*.

    grid_map must have:
        return_neighbours(x, y)

    start and goal are tuples:
        (x, y)

    Returns:
        list of positions if path exists
        None if path does not exist
    """

    if not grid_map.can_move(start[0], start[1]):
        raise ValueError(f"Start position {start} is not walkable")

    if not grid_map.can_move(goal[0], goal[1]):
        raise ValueError(f"Goal position {goal} is not walkable")

    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}

    g_score = {
        start: 0
    }

    visited = set()

    while open_list:
        current_f_score, current = heapq.heappop(open_list)

        if current == goal:
            return reconstruct_path(came_from, current)

        if current in visited:
            continue

        visited.add(current)

        for neighbor in grid_map.return_neighbours(current[0], current[1]):
            new_g_score = g_score[current] + 1

            if new_g_score < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = new_g_score

                f_score = new_g_score + manhattan_distance(neighbor, goal)
                heapq.heappush(open_list, (f_score, neighbor))

    return None