with open("testinput.txt","r") as f:
    data = f.read().splitlines()

instructions = []

for line in data:
    instructions.append(line.split(" ")[2:])

acc = 2026

for instruction in instructions:
    print(instruction)
    if "if" in instruction:
        symbole = instruction[6]
        comparaison = instruction[7]

        if symbole == "<" and acc < int(comparaison):
            #TODO traiter l'opération sur l'accumulateur
            pass
        elif symbole == ">" and acc == int(comparaison):
            #TODO traiter l'opération sur l'accumulateur
            pass
