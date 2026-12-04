import sys

with open(sys.argv[1] if len(sys.argv) > 1 else "../input/04") as f:
    barcodes = f.read().split()


def find_shortest_ins(barcode):
    for ins in range(1, len(barcode)):
        if all(len(set(barcode[n::ins]) - {"?"}) <= 1 for n in range(ins)):
            return ins
    return len(barcode)


print(sum(map(find_shortest_ins, barcodes)))
print(find_shortest_ins("".join(barcodes)))
