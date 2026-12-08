with open("input.txt", "r") as f:
    data = f.read().splitlines()

instructions = {}
coordonees = {}

def get_position(point):
    if point in coordonees:
        return coordonees[point]
    elif "from" in instructions[point]:
        instruction_reference = instructions[point]
        reference = instruction_reference[3]
        dx, dy = instructions[point][1].split(",")
        position_reference = get_position(reference)
        x, y = position_reference.split(",")

        x_final = 0
        y_final = 0

        if dx[0] == "-" :
            x_final = int(x) - int(dx[1:])
        else:
            x_final = int(x) + int(dx[1:])

        if dy[0] == "-" :
            y_final = int(y) - int(dy[1:])
        else:
            y_final = int(y) + int(dy[1:])

        return f"{x_final},{y_final}"

    else:
        # Cas between
        point1 = instructions[point][2]
        point2 = instructions[point][4]
        coordonees_point1 = get_position(point1)
        coordonees_point2 = get_position(point2)

        x1, y1 = coordonees_point1.split(",")
        x2, y2 = coordonees_point2.split(",")

        x = (int(x1) + int(x2)) // 2
        y = (int(y1) + int(y2)) // 2

        return f"{x},{y}"

for line in data:
    steps = line.split(" ")
    if 'at' in steps:
        coordonees[steps[0]] = steps[3]
    else:
        instructions[steps[0]] = steps[1:]

coordonees_pelle = get_position("SHOVEL")
print(coordonees_pelle)