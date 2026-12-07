with open("testinput.txt", "r") as f:
    data = f.read().splitlines()

instructions = {}
coordonees = {}

for line in data:
    steps = line.split(" ")
    print(steps)