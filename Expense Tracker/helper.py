def print_table(rows):
    if not rows:
        print("No expenses found.")
        return

    header = f"{'ID':<4} {'Date':<12} {'Category':<15} {'Description':<20} {'Amount':>10}"
    separator = "-" * len(header)
    print(separator)
    print(header)
    print(separator)

    for row in rows:
        id_, dt, cat, desc, amt = row

        print(f"{id_:<4} {dt:<12} {cat:<15} {desc:<20} ${amt:>9.2f}")

    print(separator)