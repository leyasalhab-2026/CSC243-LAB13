
valid_rows = []
sold = {}
kinds = {}

try:
    with open("snacks.txt", "r") as file:

        for line in file:
            parts = line.strip().split(",")

            name = parts[0]
            snack = parts[1]

            try:
                amount = int(parts[2])
            except ValueError:
                continue

            valid_rows.append([name, snack, amount])

            sold[name] = amount

            if snack not in kinds:
                kinds[snack] = []

            kinds[snack].append(name)

    print(len(valid_rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]))

    with open("big.txt", "w") as file:
        for row in valid_rows:
            name = row[0]
            amount = row[2]

            if amount >= 3:
                file.write(name + "\n")

except FileNotFoundError:
    print("File not found.")
