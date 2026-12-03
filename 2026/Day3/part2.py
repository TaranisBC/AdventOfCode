import itertools

def trouver_sommets(grille):
    sommets = []
    for x in range(len(grille)):
        for y in range(len(grille[x])):
            if grille[x][y] == "#":
                sommets.append((x,y))
    return sommets

with open("input.txt","r") as f:
    grid = f.read().splitlines()

sommets = trouver_sommets(grid)
sommets_set = set(sorted(sommets))

carres_valides = set()

for combinaison in itertools.combinations(sommets,2):
    dy = combinaison[1][0] - combinaison[0][0]
    dx = combinaison[1][1] - combinaison[0][1]
    rotation_haut = (-dx, dy)
    rotation_bas = (dx, -dy)

    sommet1_haut = (combinaison[0][0] + rotation_haut[0], combinaison[0][1] + rotation_haut[1])
    sommet2_haut = (combinaison[1][0] + rotation_haut[0], combinaison[1][1] + rotation_haut[1])

    if sommet1_haut in sommets_set and sommet2_haut in sommets_set:
        carres_valides.add(tuple(sorted([combinaison[0], combinaison[1], sommet1_haut, sommet2_haut])))

    sommet1_bas = (combinaison[0][0] + rotation_bas[0], combinaison[0][1] + rotation_bas[1])
    sommet2_bas = (combinaison[1][0] + rotation_bas[0], combinaison[1][1] + rotation_bas[1])

    if sommet1_bas in sommets_set and sommet2_bas in sommets_set:
        carres_valides.add(tuple(sorted([combinaison[0], combinaison[1], sommet1_bas, sommet2_bas])))

print(len(carres_valides))


