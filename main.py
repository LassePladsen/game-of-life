"""
Conway's Game of Life

Rules:
1: Any live cell with fewer than two live neighbours dies, as if by underpopulation.
2: Any live cell with two or three live neighbours lives on to the next generation.
3: Any live cell with more than three live neighbours dies, as if by overpopulation.
4: Any dead cell with exactly three live neighbours becomes a live cell, as if by reproduction.
"""

import logging
import sys
import numpy as np

# Grid = list[list[str]]


class Grid:
    def __init__(
        self,
        grid_size: int = 5,
        dead_char: str = " ",
        alive_char: str = "x",
        border_start: str = "[",
        border_end: str = "]",
        seed: int | None = None,
    ) -> None:
        self._seed = seed
        self._grid_size = grid_size
        self._dead_char = dead_char
        self._alive_char = alive_char
        self._border_start = border_start
        self._border_end = border_end

        self.logger = logging.getLogger(__name__)
        # logging.basicConfig(filename='main.log', level=logging.INFO)
        self.logger.setLevel(logging.INFO)
        handler = logging.StreamHandler(sys.stdout)
        self.logger.addHandler(handler)

        self._rng = np.random.default_rng(seed)
        self.reset()

    def _calculate_neighbour_sum(self, row, col):
        self.logger.debug(f"Calculating neighbour sum for {row=}, {col=}")
        neighbours_sum = 0

        # Left side
        if col > 0:
            # Left of cell
            neighbours_sum += self.grid[row, col - 1]
            if row > 0:
                # Diagonal up left of cell
                neighbours_sum += self.grid[row - 1, col - 1]
            if row < self._grid_size - 1:
                # Diagonal down left of cell
                neighbours_sum += self.grid[row + 1, col - 1]

        # right side
        if col < self._grid_size - 1:
            # right of cell
            neighbours_sum += self.grid[row, col + 1]
            if row > 0:
                # Diagonal up right of cell
                neighbours_sum += self.grid[row - 1, col + 1]
            if row < self._grid_size - 1:
                # Diagonal down right of cell
                neighbours_sum += self.grid[row + 1, col + 1]

        # Above
        if row > 0:
            neighbours_sum += self.grid[row - 1, col]

        # Below
        if row < self._grid_size - 1:
            neighbours_sum += self.grid[row + 1, col]

        return neighbours_sum

    @property
    def generation(self):
        return self._generation

    def reset(self):
        self.grid = self._rng.integers(0, 2, (self._grid_size, self._grid_size))
        self._generation = 0

    def print(self):
        print(f"Generation {self.generation}")
        print(self.grid)
        # for row in self.grid:
        #     print(self.border_start, end="")
        #     for cell in row:
        #         print(cell, end="")
        # print(self.border_end)

    def step(self):
        for row in range(self._grid_size):
            for col in range(self._grid_size):
                num_alive_neighbours = self._calculate_neighbour_sum(row, col)
                self.logger.debug("LP num_alive_neighbours: ", num_alive_neighbours)

                # Living cell
                if self.grid[row, col]:
                    # Die
                    if num_alive_neighbours < 2 or num_alive_neighbours > 3:
                        self.logger.debug("Cell dying")
                        self.grid[row, col] = 0
                    else:
                        self.logger.debug("Cell lives on")

                # Dead cell
                else:
                    # Come to live
                    if num_alive_neighbours == 3:
                        self.logger.debug("Cell coming to life")
                        self.grid[row, col] = 1

        self._generation += 1


# # grid = [[DEAD_CHAR] * GRID_SIZE] * GRID_SIZE
# # grid: Grid | None = []

# def init_grid() -> Grid:
#     grid = [[DEAD_CHAR] * GRID_SIZE] * GRID_SIZE
#     for row in range(GRID_SIZE):
#         for cell in range(GRID_SIZE):
#             char = aLIVE_CHAR if random.randint(0, 1) else DEAD_CHAR
#             grid[row][cell] = char
#     return grid


def main():
    grid = Grid(grid_size=5)
    grid.print()
    grid.step()
    print()
    grid.print()


if __name__ == "__main__":
    main()
