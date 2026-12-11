with open("input.txt","r") as f:
    data = f.read().splitlines()

acc = 2026

for line in data:
    print(line)
    instructions = line.split(" ")
    calcul = " ".join(instructions[:5])
    if "if" in line:
        symbole = instructions[7]
        comparaison = instructions[8]

        if symbole == "<" and acc < int(comparaison):
            exec(calcul)
        elif symbole == ">" and acc > int(comparaison):
            exec(calcul)
    else:
        exec(calcul)

print(acc)
