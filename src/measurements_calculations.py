
# measurement converters

# weight converter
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

# volume converter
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

# time Converter
def time_converter():
    unit = input("Is the time in hours or minutes? ").strip().lower()
    try:
        time = float(input("Enter the time (e.g 5.0/ 60.3): "))
    except ValueError:
        print("Invalid Number. Please enter a valid numerical value")
    
    if unit == "hours":
        converted_time = round(time * 60, 2)
        print(f"{time} hours is equal to {converted_time} minutes")
    elif unit == "minutes":
        converted_time = round(time / 60, 2)
        print(f"{time} minutes is equal to {converted_time} hours")
    else:
        print("Invalid unit. Please enter either hours or minutes")