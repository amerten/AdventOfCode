def match(barcode, size):
    c = list(barcode[:size])
    for i, b in enumerate(barcode):
        if barcode[i] == '?':
            continue
        if c[i % size] == '?':
            c[i % size] = barcode[i]
        elif c[i % size] != barcode[i]:
            return False
    return True


def min_match(barcode):
    for s in range(1, len(barcode)):
        if match(barcode, s):
            return s
    return len(barcode)


barcodes = open(0).read().splitlines()
print("Part 1: " + str(sum(list(map(min_match, barcodes)))))
print("Part 2: " + str(min_match("".join(barcodes))))
