with open("input.txt","r") as f:
    barcodes = f.read().splitlines()

def check_all_match(groups: list[str], outlier: str) -> bool:
    columns = []
    for i in range(len(groups[0])):
        col_group = ""
        for group in groups:
            col_group += group[i]
        columns.append(set(col_group))
    if all(len(col) == 1 or len(col) == 2 and "?" in col for col in columns):
        if outlier == "":
            return True
        else:
            all_match = True
            for i in range(len(outlier)):
                if outlier[i] != "?" and outlier[i] not in columns[i] and columns[i] != set("?"):
                    all_match = False
            return all_match


    return False

nb_instructions = 0
for barcode in barcodes:
    barcode_characters = set(barcode)
    if len(barcode_characters) == 1:
        nb_instructions += 1
    elif len(barcode_characters) == 2 and "?" in barcode_characters:
        nb_instructions += 1
    else:
        group_found = False
        for i in range(2, len(barcode)):
            groups = [barcode[j:j+i] for j in range(0, len(barcode), i)]
            outlier = ""
            if len(groups[-1]) != len(groups[0]):
                outlier = groups.pop()
            matching_groups = check_all_match(groups, outlier)
            if matching_groups:
                nb_instructions += len(groups[0])
                group_found = True
                break
        if not group_found:
            nb_instructions += len(barcode)

print(nb_instructions)
