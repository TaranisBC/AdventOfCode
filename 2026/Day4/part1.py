with open("testinput.txt","r") as f:
    barcodes = f.read().splitlines()

def check_all_match(groups: list[str]) -> bool:
    columns = []
    for i in range(len(groups)):
        col_group = ""
        for group in groups:
            col_group += group[i]
        columns.append(col_group)

    print(columns)

nb_instructions = 0
for barcode in barcodes:
    barcode_characters = set(barcode)
    if len(barcode_characters) == 1:
        nb_instructions += 1
    elif len(barcode_characters) == 2 and "?" in barcode_characters:
        nb_instructions += 1
    elif len(barcode_characters) == len(barcode):
        # Pas 100% certain, à confirmer
        nb_instructions += len(barcode_characters)
    else:
        for i in range(2, len(barcode)):
            groups = [barcode[j:j+i] for j in range(0, len(barcode), i)]
            outlier = ""
            if len(groups[-1]) != len(groups[0]):
                outlier = groups.pop()





print(nb_instructions)
print(check_all_match(["rgb", "rgb", "rgb"]))
