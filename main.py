from simulator.grid_map import GridMap
from simulator.astar import astar
from simulator.visualizer import draw_grid


grid = GridMap(12, 10)

grid.obstacles = {
    (5, 0), (5, 1), (5, 2), (5, 3),
    (5, 4), (5, 5), (5, 6), (5, 7),
    (5, 8),
}

start = (2, 2)
goal = (9, 6)

path = astar(grid, start, goal)

path = astar(grid, start, goal)

print(path)
grid.print_map(path=path, start=start, goal=goal)

draw_grid(grid, path=path, start=start, goal=goal)