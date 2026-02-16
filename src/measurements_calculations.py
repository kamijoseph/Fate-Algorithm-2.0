
# measurement converters
def weight_converter():
    unit = input("is the weight in pounds or kilograms?: ").strip().lower()
    try:
        weight = float(input("enter the weight to be converted in {unit}: "))
    except ValueError:
        print("enter a valid number.")

    if unit == "pounds":
        converted_weight = round(weight / 2.20462, 3)
        print(
            f"{weight} {unit} is equal to {converted_weight} kilograms"
        )
    elif unit == "kilograms":
        converted_weight = round(weight * 2.20462, 3)
        print(
            f"{weight} {unit} is equal to {converted_weight} pounds"
        )
    else:
        print("invalid input. input pounds or kilograms")