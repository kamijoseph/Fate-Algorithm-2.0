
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
def calculate_median(numbers: list) -> float:
    numbers.sort()
    if len(numbers) % 2 == 1:
        return numbers[len(numbers) // 2]
    else:
        num1, num2 = numbers[len(numbers) // 2 - 1], numbers[len(numbers) // 2]
        return calculate_mean([num1, num2])
    
# main function
def main():
    print("mean, median and mode calculator")

    active = True
    while active:
        numbers = []

        try:
            users_list = input("enter a list of numbers separated by commas (eg. (1, 2, 3, 4, 5, 6): ")
            numbers = list(map(int, users_list.split(',')))
        except ValueError:
            print("invalid input. allowed input (1, 2, 3, 4) seperated by commas")
            continue

        choices = [1, 2, 3, 4]
        user_choice = int(input("type 1 for mean, 2 for median, 3 for mode or 4 for all of them together: "))

        if user_choice not in choices:
            print("invalid input. press 1, 2, 3, or 4")
        
        match user_choice:
            case 1:
                mean = calculate_mean(numbers)
                print(f"the mean is: {mean:.2f}")
            case 2:
                median = calculate_median(numbers)
                print(f"the median is: {median:.2f}")
            case 3:
                mode = find_mode(numbers)
                print(f"the mode is {mode}")
            case 4:
                mean = calculate_mean(numbers)
                median = calculate_median(numbers)
                mode = find_mode(numbers)
                print(
                    f"the mean is {mean:.2f}, the median is {median:.2f} and the mode is {mode}"
                )
        
        go_again = input("would you like to calculate some more (y/n): ").strip().lower()
        if go_again != "y":
            print("exiting.....")
            break

if __name__ == "__main__":
    main()