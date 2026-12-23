"""ShadowFox Beginner Task 1 — Variables."""


def main():
    pi = 22 / 7
    print(f"pi = {pi}")
    print(f"Data type of pi: {type(pi).__name__}")

    # 'for' is a reserved Python keyword and cannot be used as a variable name.
    for_value = 4
    print("'for' is reserved; use a different variable name such as for_value.")
    print(f"for_value = {for_value}")

    principal = 10000.0
    rate = 5.0
    time_years = 3
    simple_interest = principal * rate * time_years / 100
    print(f"Simple interest for 3 years: ₹{simple_interest:,.2f}")


if __name__ == "__main__":
    main()
