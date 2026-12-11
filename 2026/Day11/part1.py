with open("testinput.txt","r") as f:
    data = f.read().splitlines()

instructions = []

for line in data:
    instructions.append(line.split(" ")[2:])

acc = 2026

for instruction in instructions:
    print(instruction)