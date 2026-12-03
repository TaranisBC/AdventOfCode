import itertools
import numpy as np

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

combinaisons = list(itertools.combinations(sommets,2))
# coord = tuple(sum(x) for x in zip(coord, change))
carres_valides = set()

for combinaison in combinaisons:
    dy = combinaison[1][0] - combinaison[0][0]
    dx = combinaison[1][1] - combinaison[0][1]
    rotation_haut = (-dx, dy)
    rotation_bas = (dx, -dy)

    sommet1_haut = tuple(sum(x) for x in zip(combinaison[0], rotation_haut))
    sommet2_haut = tuple(sum(x) for x in zip(combinaison[1], rotation_haut))

    sommet1_bas = tuple(sum(x) for x in zip(combinaison[0], rotation_bas))
    sommet2_bas = tuple(sum(x) for x in zip(combinaison[1], rotation_bas))

    nouveaux_carres = [[combinaison[0], combinaison[1], sommet1_haut, sommet2_haut], [combinaison[0], combinaison[1], sommet1_bas, sommet2_bas]]

    for carre in nouveaux_carres:
        if any(c[0] < 0 or c[1] < 0 for c in carre):
            pass
        elif len(set(carre)) != 4:
            pass

        else:
            if all(c in sommets_set for c in carre):
                carre.sort()
                carres_valides.add(tuple(carre))

print(len(carres_valides))


