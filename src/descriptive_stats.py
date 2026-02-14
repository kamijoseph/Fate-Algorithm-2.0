
# descriptive statistics: mean, mode, median

# calculate mean
def calculate_mean(numbers: list) -> float:
    total = sum(numbers)
    mean_value = total / len(numbers)
    return mean_value

# find mode
def find_mode(numbers: list) -> int:
    max_count = (0, 0)
    for number in numbers:
        occurs = numbers.count(number)
        if occurs > max_count[0]:
            max_count = (occurs, number)
    return max_count[1]

# find the median
def calculate_median(numbers: list) -> int:
    numbers.sort()
    if len(numbers) % 2 == 1:
        return numbers[len(numbers) // 2]
    else:
        num1, num2 = numbers[len(numbers) // 2 - 1], numbers[len(numbers) // 2]
        return calculate_mean([num1, num2])