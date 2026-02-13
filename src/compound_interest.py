
def get_positive_float(user_input: str) -> float:
    try:

        value = float(input(user_input))

        if value > 0:
            return value
        else:
            print("inputs must be above 0")

    except ValueError as e:
        print("invalid input. input numric value. error:\n", e)

def calculate_compound_interest(principal: float, rate:float, years:float) -> float:
    amount = principal * (1 + rate / 100) ** years
    print(amount)
    return amount


def main():
    pass

if __name__ == "__main__":
    main()