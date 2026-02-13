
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

binomial_distributions(10, 0.4, 3)