def get_square_coordinates(grid):
    coordinates = []
    max_width = len(grid[0]) - 1
    max_height = len(grid) - 1
    current_width = 1
    while current_width <= max_width:
        for y in range(max_height):
            for x in range(max_width):
                if x + current_width <= max_width and y + current_width <= max_height:
                    square_coordinates = ([y,x], [y, x + current_width], [y + current_width, x], [y + current_width, x + current_width])
                    if all(grid[c[0]][c[1]] == "#" for c in square_coordinates):
                        coordinates.append(square_coordinates)
        current_width += 1
    return coordinates




with open("input.txt","r") as f:
    grid = f.read().splitlines()

square_coordinates = get_square_coordinates(grid)
print(len(square_coordinates))