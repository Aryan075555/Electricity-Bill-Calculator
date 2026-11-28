def bill(units):
    # Calculate slab-wise electricity charges
    if units <= 100:
        energy = units * 3
    elif units <= 200:
        energy = (100 * 3) + ((units - 100) * 5)
    else:
        energy = (100 * 3) + (100 * 5) + ((units - 200) * 8)

    fixed = 50
    tax = (energy + fixed) * 0.05
    total = energy + fixed + tax

    return energy, fixed, tax, total


def main():
    units = int(input("Enter units consumed: "))

    if units < 0:
        print("Invalid input! Units cannot be negative.")
        return

    energy, fixed, tax, total = bill(units)

    print(f"Energy Charge: {energy:.2f}")
    print(f"Fixed Charge: {fixed:.2f}")
    print(f"Tax: {tax:.2f}")
    print(f"Total Bill: {total:.2f}")


if __name__ == "__main__":
    main()