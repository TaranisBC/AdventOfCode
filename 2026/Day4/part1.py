with open("testinput.txt","r") as f:
    barcodes = f.read().splitlines()


nb_instructions = 0
for barcode in barcodes:
    barcode_characters = set(barcode)
    if len(barcode_characters) == 1:
        nb_instructions += 1
    elif len(barcode_characters) == 2 and "?" in barcode_characters:
        nb_instructions += 1
    else:
        for i in range(2, len(barcode)):
            groups = [barcode[j:j+i] for j in range(0, len(barcode), i)]
            print(groups)



print(nb_instructions)

