import math

with open("input.txt","r") as f:
    data = f.read().splitlines()

numbers = [int(x) for x in data]

all_ids = set(numbers)

id_count = {}

for id in all_ids:
    id_count[id] = numbers.count(id)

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
