
# binmial distribution
from math import comb
import time

def binomial_distributions(n:int, p:float, k:int):
    try:
        if (0 <= p <= 1):
            probability = comb(n, k) * (p**k) * ((1-p) **(n-k))
            print(
                f"\nthe probability of getting exactly {k} successes in {n} trials is {probability:.4f}\n"
            )
        else:
            print("\nerror: probability must be between 0 and 1\n")

    except ValueError:
        print("enter a valid numerical value")


# main
def main():

    print("=== binomial distribution calculator ===\n")
    print("=== solution must have a binary outcome ===")
    print("=== trials should be indipendent ===")
    print("=== number of trials should be included ===")
    print("=== the probability of each trial should be equal ===")
    print("=== the probability should be between 0 and 1 ===\n")
    print("-"*50)

    calculate_bs = int(input("press 1 to calculate, press 2 to exit: "))

    if calculate_bs == 1:
        running = True
    elif calculate_bs == 2:
        print("thank you for using binomial distribution calculater")
        print("exiting.....")
        time.sleep(1)
        running = False
    else:
        print("ivalid choice.")
        print("exiting.....")
        time.sleep(1)
        running = False

    while running:
        n = int(input("enter the number of trials (n): "))
        p = float(input("enter the probability of success in a single try(p): "))
        k = int(input("enter the number of successes (k): "))

        # calculate the binomial distribution
        print("\ncalculating binomial distribution....")
        time.sleep(1)
        binomial_distributions(n, p, k)

        calculate_again = input("would you like to calculate again? (y/n): ")
        if calculate_again != "y":
            print("exiting.....")
            time.sleep(1)
            break

        
if __name__ == "__main__":
    main()