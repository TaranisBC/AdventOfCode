import math

with open("input.txt","r") as f:
    ids = [int(x) for x in f.read().splitlines()]

distinct_ids = set(ids)
id_count = {}

for id in distinct_ids:
    id_count[id] = ids.count(id)

most_common = []
# Partie 2
least_common = []

for i in range(3):
    most_common.append(max(id_count, key=lambda k: id_count[k]))
    id_count.pop(most_common[i])
    # Partie 2
    least_common.append(min(id_count, key=lambda k: id_count[k]))
    id_count.pop(least_common[i])

print(math.prod(most_common))
# Partie 2
print(math.prod(least_common))
