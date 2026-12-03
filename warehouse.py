import random

class Warehouse:

    def __init__(self, width, height, density, seed=42):
        self.width = width
        self.height = height
        self.density = density
        self.seed = seed

        self.start = (0, height - 1)
        self.goal = (width - 1, 0)

        self.obstacles = self.generate_obstacles()

    def generate_obstacles(self):
        rng = random.Random(self.seed)

        eligible_cells = [
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
            if (x, y) not in (self.start, self.goal)
        ]

        n_obstacles = int(
            self.width * self.height * self.density
        )

        return set(rng.sample(eligible_cells, n_obstacles))

    def is_valid(self, state):
        x, y = state

        return (
            0 <= x < self.width
            and 0 <= y < self.height
            and state not in self.obstacles
        )

    # returns valid states for next move
    def get_neighbours(self, state):
        x, y = state

        candidates = [
            (x, y - 1),
            (x, y + 1),
            (x - 1, y),
            (x + 1, y)
        ]

        return [
            cell for cell in candidates
            if self.is_valid(cell)
        ]

    def display(self):
        for y in range(self.height):
            for x in range(self.width):
                cell = (x, y)

                if cell == self.start:
                    symbol = "S"
                elif cell == self.goal:
                    symbol = "G"
                elif cell in self.obstacles:
                    symbol = "#"
                else:
                    symbol = "."

            print(symbol, end=" ")

        print()