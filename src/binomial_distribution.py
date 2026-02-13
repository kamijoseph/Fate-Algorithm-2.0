
# binmial distribution
from math import comb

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

    running = True
    while running:
        n = int(input("enter the number of trials (n): "))
        p = float(input("enter the probability of success in a single try(p): "))
        k = int(input("enter the number of successes (k)"))



if __name__ == "__main__":
    main()