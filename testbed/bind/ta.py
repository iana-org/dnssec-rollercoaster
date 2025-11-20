import fileinput

print("trust-anchors {")

with fileinput.input(encoding="utf-8") as fp:
    for line in fp:
        if line.startswith(";"):
            continue
        ta = line.split()
        print(f'"{ta[0]}" initial-ds {ta[3]} {ta[4]} {ta[5]} "{ta[6]}";')

print("};")
