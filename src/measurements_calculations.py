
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

def volume_converter():
    unit = input("is the volume in litres or gallons?: ").strip().lower()
    try:
        volume = float(input("enter the volume to be converted in {unit}: "))
    except ValueError:
        print("enter a valid number.")

    if unit == "litres":
        converted_volume = round(volume * 0.264172, 3)
        print(
            f"{volume} {unit} is equal to {converted_volume} gallons"
        )
    elif unit == "gallons":
        converted_volume = round(volume / 0.264172, 3)
        print(
            f"{volume} {unit} is equal to {converted_volume} litres"
        )
    else:
        print("invalid input. enter either litres or gallons")