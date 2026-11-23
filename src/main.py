from calculator import add, subtract, multiply, divide


def main() -> None:
    print("2 + 3 =", add(2, 3))
    print("7 - 4 =", subtract(7, 4))
    print("6 * 5 =", multiply(6, 5))
    print("9 / 3 =", divide(9, 3))


if __name__ == "__main__":
    main()
