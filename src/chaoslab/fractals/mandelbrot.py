def escape_grid(width=80, height=40, max_iterations=50,
                x_min=-2.2, x_max=1.0, y_min=-1.5, y_max=1.5):
    """Return a 2-D list of Mandelbrot escape counts."""
    if min(width, height, max_iterations) <= 0:
        raise ValueError("width, height and max_iterations must be positive")
    grid = []
    for row in range(height):
        imaginary = y_max - row*(y_max-y_min)/max(1, height-1)
        values = []
        for col in range(width):
            real = x_min + col*(x_max-x_min)/max(1, width-1)
            c = complex(real, imaginary)
            z = 0j
            count = 0
            while count < max_iterations and abs(z) <= 2:
                z = z*z + c
                count += 1
            values.append(count)
        grid.append(values)
    return grid


def write_pgm(path, grid):
    """Write escape counts as an ASCII PGM image."""
    height = len(grid)
    width = len(grid[0]) if height else 0
    maximum = max((max(row) for row in grid), default=1)
    with open(path, "w", encoding="ascii") as handle:
        handle.write(f"P2\\n{width} {height}\\n{maximum}\\n")
        for row in grid:
            handle.write(" ".join(map(str, row)) + "\\n")
