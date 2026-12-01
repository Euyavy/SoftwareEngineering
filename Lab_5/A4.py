
from collections import Counter
def decode_rle(sequence):
    result = ""
    count = ""
    for symbol in sequence:
        if symbol.isdigit():
            count += symbol
        else:
            if count:
                result += symbol * int(count)
                count = ""
            else:
                result += symbol
    return result
def read_sequences(filename):
    proteins = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 3:
                continue
            protein_name = parts[0]
            organism = parts[1]
            sequence = decode_rle(parts[2])
            proteins.append({
                "name": protein_name,
                "organism": organism,
                "sequence": sequence
            })
    return proteins
def search_sequence(proteins, sequence):
    sequence = decode_rle(sequence)
    found = []
    for protein in proteins:
        if sequence in protein["sequence"]:
            found.append(protein)
    return found
def compare_proteins(proteins, name1, name2):
    protein1 = None
    protein2 = None
    for protein in proteins:
        if protein["name"] == name1:
            protein1 = protein
        if protein["name"] == name2:
            protein2 = protein
    if protein1 is None or protein2 is None:
        missing = []
        if protein1 is None:
            missing.append(name1)
        if protein2 is None:
            missing.append(name2)
        return "MISSING: " + ", ".join(missing)
    sequence1 = protein1["sequence"]
    sequence2 = protein2["sequence"]
    difference = 0
    for a, b in zip(sequence1, sequence2):
        if a != b:
            difference += 1
    difference += abs(len(sequence1) - len(sequence2))
    return str(difference)
def find_mode(proteins, protein_name):
    for protein in proteins:
        if protein["name"] == protein_name:
            sequence = protein["sequence"]
            counts = Counter(sequence)
            max_count = max(counts.values())
            amino_acid = min(
                letter for letter, count in counts.items()
                if count == max_count
            )
            return amino_acid, max_count
    return None
def main():
    proteins = read_sequences("sequences.txt")
    with open("commands.txt", "r", encoding="utf-8") as file:
        commands = file.readlines()
    output = []
    output.append("Иван Иванов")
    output.append("Genetic Searching")
    number = 0
    for command in commands:
        parts = command.rstrip("\n").split("\t")
        if not parts or not parts[0]:
            continue
        operation = parts[0]
        number += 1
        output.append("-" * 70)
        if operation == "search":
            sequence = parts[1]
            found = search_sequence(proteins, sequence)
            output.append(f"{number:03d}  search  {sequence}")
            output.append("organism\t\t\tprotein")
            if found:
                for protein in found:
                    output.append(
                        protein["organism"] + "\t\t" +
                        protein["name"]
                    )
            else:
                output.append("NOT FOUND")
        elif operation == "diff":
            name1 = parts[1]
            name2 = parts[2]
            result = compare_proteins(
                proteins, name1, name2
            )
            output.append(
                f"{number:03d}  diff  {name1}  {name2}"
            )
            output.append("amino-acids difference:")
            output.append(result)
        elif operation == "mode":
            protein_name = parts[1]
            result = find_mode(proteins, protein_name)
            output.append(
                f"{number:03d}  mode  {protein_name}"
            )
            output.append("amino-acid occurs:")
            if result is None:
                output.append("MISSING: " + protein_name)
            else:
                amino_acid, count = result
                output.append(f"{amino_acid}\t\t{count}")
    output.append("-" * 70)
    with open("genedata.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(output))
    print("Обработка завершена")
    print("Результат записан в genedata.txt")
main()
