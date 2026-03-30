def move_disk(from_rod, to_rod, rods):
    disk = rods[from_rod].pop()
    rods[to_rod].append(disk)
    print(f"Перемістити диск з {from_rod} на {to_rod}: {disk}")
    print(f"Проміжний стан: {rods}")


def hanoi(n, source, auxiliary, target, rods):
    if n == 1:
        move_disk(source, target, rods)
        return
    hanoi(n - 1, source, target, auxiliary, rods)
    move_disk(source, target, rods)
    hanoi(n - 1, auxiliary, source, target, rods)


def main():
    n = int(input("Введіть кількість дисків: "))
    rods = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }

    print(f"Початковий стан: {rods}")
    hanoi(n, "A", "B", "C", rods)
    print(f"Кінцевий стан: {rods}")


if __name__ == "__main__":
    main()