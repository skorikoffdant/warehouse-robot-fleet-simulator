import pygame


CELL_SIZE = 40

FREE_COLOR = (245, 245, 245)
OBSTACLE_COLOR = (40, 40, 40)
GRID_COLOR = (200, 200, 200)
PATH_COLOR = (255, 165, 0)
START_COLOR = (50, 120, 255)
GOAL_COLOR = (50, 180, 80)


def draw_grid(grid_map, path=None, start=None, goal=None):
    pygame.init()

    window_width = grid_map.width * CELL_SIZE
    window_height = grid_map.height * CELL_SIZE

    screen = pygame.display.set_mode((window_width, window_height))
    pygame.display.set_caption("Warehouse Robot Fleet Simulator - A* Path")

    path_set = set(path or [])

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(FREE_COLOR)

        for y in range(grid_map.height):
            for x in range(grid_map.width):
                pos = (x, y)

                rect = pygame.Rect(
                    x * CELL_SIZE,
                    y * CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE,
                )

                if pos in grid_map.obstacles:
                    pygame.draw.rect(screen, OBSTACLE_COLOR, rect)
                else:
                    pygame.draw.rect(screen, FREE_COLOR, rect)

                pygame.draw.rect(screen, GRID_COLOR, rect, 1)

        for pos in path_set:
            x, y = pos

            center = (
                x * CELL_SIZE + CELL_SIZE // 2,
                y * CELL_SIZE + CELL_SIZE // 2,
            )

            pygame.draw.circle(screen, PATH_COLOR, center, CELL_SIZE // 5)

        if start is not None:
            x, y = start
            rect = pygame.Rect(
                x * CELL_SIZE,
                y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )
            pygame.draw.rect(screen, START_COLOR, rect)

        if goal is not None:
            x, y = goal
            rect = pygame.Rect(
                x * CELL_SIZE,
                y * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE,
            )
            pygame.draw.rect(screen, GOAL_COLOR, rect)

        pygame.display.flip()

    pygame.quit()