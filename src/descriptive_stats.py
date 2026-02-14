
# descriptive statistics: mean, mode, median
def calculate_mean(numbers: list) -> float:
    total = sum(numbers)
    mean_value = total / len(numbers)
    return mean_value

calculate_mean([2, 4, 6, 8])