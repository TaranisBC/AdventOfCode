import itertools

puzzle = "[*7] [*5] [bksp] [1->9] [0->2] [9] [7] [oct] [/2]"
#puzzle = "[9] [*9] [/2] [1->9] [oct] [bksp]"
buttons = puzzle.split(" ")

combos = [c for x in range(2, 4) for c in itertools.product(buttons, repeat = x)]
useless_if_all = []

for button in buttons:
    if button[1] in ["o", "b", "*", "/"] or "->" in button:
        useless_if_all.append(button)

valuable_combos = []
for combo in combos:
    if all(c in useless_if_all for c in combo):
        continue
    valuable_combos.append(combo)

singles = []
for button in buttons:
    if button in useless_if_all:
        continue
    else:
        singles.append(button)

numbers = set()
for single in singles:
    numbers.add(int(single[1:-1]))

for i in range(len(valuable_combos)):
    combo = valuable_combos[i]
    while True:
        if combo[0] in useless_if_all:
            combo = combo[1:]
        else:
            valuable_combos[i] = combo
            break

true_combos = set(valuable_combos)
print(len(true_combos))

for combo in true_combos:
    display = "0"
    for button in combo:
        if display == "0" and button in useless_if_all:
            continue
        instruction = button[1:-1]
        if len(instruction) == 1:
            display += instruction
        elif instruction[0] == "*":
            num = int(display) * int(instruction[1:])
            display = str(num)
        elif instruction[0] == "/":
            num = int(display) // int(instruction[1:])
            display = str(num)
        elif instruction == "bksp":
            display = display[:-1]
        elif instruction == "oct":
            display = format(int(display), "o")
        elif "->" in instruction:
            replacements = instruction.split("->")
            display = display.replace(replacements[0], replacements[1])
    if len(display) > 0:
        numbers.add(int(display))

print(sum(numbers))