
def get_positive_float(user_input: str) -> float:
    while True:
        try:

            value = float(input(user_input))

            if value > 0:
                return value
            else:
                print("inputs must be above 0")

        except ValueError as e:
            print("invalid input. input numric value. error:\n", e)

def calculate_compound_interest(principal: float, rate:float, years: float):
    amount = principal * (1 + rate / 100) ** years
    return amount


def main():
    print("simple compound interest calculator.\n")

    calculations = input("do you wish to calculate compound interest? (y/n): ").strip().lower()
    if calculations == "y":
        running = True
    else:
        print("exiting.....")
        running = False

    while running:
        # compound interest calculations
        # principal, rate and years
        principal = get_positive_float("enter the principal amount ($): ")
        rate = get_positive_float("enter the annual interest rate (%): ")
        years = get_positive_float("enter the number of years: ")

        amount = principal * (1 + rate / 100) ** years

        # display principal, rate, time and amount after compound interest
        print(f"\nprincipal amount: ${principal:.2f}")
        print(f"annual interest rate: {rate:.2f}%")
        print(f"time in years: {years:.2f}\n")
        print(
            f"the amount after {years:.2} years: ${amount:.2f}"
        )


        calculate_again = input("\nwould you like to calculate again? (y/n): ").strip().lower()
        if calculate_again != "y":
            print("exiting.....")
            break

if __name__ == "__main__":
    main()