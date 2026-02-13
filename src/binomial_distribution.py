
# binmial distribution
from math import comb

def binomial_distributions(n:int, p:float, k:int):
    try:
        if not (0 <= p <= 1):
            print("error: probability must be between 0 and 1")
        
        probability = comb(n, k) * (p**k) * ((1-p) **(n-k))
        print(
            f"\nthe probability of getting exactly {k} number of successes in {n} number of trials is{probability:.4f}"
        )

    except ValueError:
        print("enter a valid numerical value")

binomial_distributions(10, 4, 3)