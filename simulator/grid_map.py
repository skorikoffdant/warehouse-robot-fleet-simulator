class GridMap:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.obstacles = ()

    def check_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def check_obstacle(self, x, y):
        if (x, y) in self.obstacles:
            return False
        return True

    def can_move(self, x, y):
        return self.check_bounds(x, y) and self.check_obstacle(x, y)

    def return_neighbours(self, x, y):
        neighbours = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
        return [cell for cell in neighbours if self.can_move(cell[0], cell[1])]

    def print_map(self, path=None, start=None, goal=None):
        path = set(path or [])

        for y in range(self.height):
            row = ""

            for x in range(self.width):
                pos = (x, y)

                if pos == start:
                    row += "S"
                elif pos == goal:
                    row += "G"
                elif pos in self.obstacles:
                    row += "#"
                elif pos in path:
                    row += "*"
                else:
                    row += "."

            print(row)