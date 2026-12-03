def get_square_coordinates(grid):
    coordinates = []
    max_width = len(grid[0]) - 1
    max_height = len(grid) - 1
    current_width = 1
    while current_width <= max_width:
        for y in range(max_height):
            for x in range(max_width):
                square_coordinates = ([y,x], [y, x + current_width], [y + current_width, x], [y + current_width, x + current_width])
                if all(c[0] == "#" and c[1] == "#" for c in square_coordinates):
                    coordinates.append(square_coordinates)




with open("testinput.txt","r") as f:
    grid = f.read().splitlines()

get_square_coordinates(grid)