def verifier_connections(point, grille):
    connections_possibles = []
    combinaisons = [("G", "D"), ("G", "B"), ("G", "H"), ("D", "B"), ("D", "H"), ("B", "H")]
    connection = ["-", "7", "J", "F", "L", "|"]
    #haut i-1, j
    #bas i+1, j
    #gauche i, j-1
    #droite i, j+1

    haut = grille[point[0] - 1][point[1]]
    bas = grille[point[0] + 1][point[1]]
    gauche = grille[point[0]][point[1] - 1]
    droite = grille[point[0]][point[1] + 1]

    if haut in ["|", ".", "F", "7"]:
        connections_possibles.append("H")

    if bas in ["|", ".", "L", "J"]:
        connections_possibles.append("B")

    if droite in ["-", ".", "7", "J"]:
        connections_possibles.append("D")

    if gauche in ["-", ".", "L", "F"]:
        connections_possibles.append("G")

    if len(connections_possibles) == 2:
        for i in range(len(combinaisons)):
            if combinaisons[i][0] in connections_possibles and combinaisons[i][1] in connections_possibles:
                return connection[i]
    elif "G" in connections_possibles and "D" in connections_possibles and gauche != "." and droite != ".":
        return "-"
    elif "H" in connections_possibles and "B" in connections_possibles and haut != "." and bas != ".":
        return "|"
    elif "G" in connections_possibles and "B" in connections_possibles and gauche != "." and bas != ".":
        return "7"
    elif "G" in connections_possibles and "H" in connections_possibles and gauche != "." and haut != ".":
        return "J"
    elif "D" in connections_possibles and "B" in connections_possibles and droite != "." and bas != ".":
        return "F"
    elif "D" in connections_possibles and "H" in connections_possibles and droite != "." and haut != ".":
        return "L"
    else:
        return ""


with open("input.txt","r") as f:
    grid = f.read().splitlines()

#### Setup
for i in range(len(grid)):
    grid[i] = "X" + grid[i] + "X"

boundary = "X" * len(grid[0])
grid.insert(0,boundary)
grid.append(boundary)

for i in range(len(grid)):
    grid[i] = [x for x in grid[i]]

print(grid)

#### Résolution
while True:
    nouvelles_connections = 0
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] in ["X", "#", "F", "J", "L", "7", "-", "|"]:
                continue
            connection = verifier_connections((i, j), grid)
            if connection != "":
                nouvelles_connections += 1
                grid[i][j] = connection
    if nouvelles_connections == 0:
        break

for line in grid:
    print(line)

temps_impression = {
    "|" : 2,
    "-" : 3,
    "F" : 5,
    "7" : 7,
    "L" : 11,
    "J" : 13
}

temps = 0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] in temps_impression.keys():
            temps_pour_trace = temps_impression[grid[i][j]] * (1 + (i - 1) + (1000 * (j-1)))
            temps += temps_pour_trace

print(temps)
