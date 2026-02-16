
# measurement converters

# distance converter
def distance_converter():
    unit = input("is the distance in miles or kilometers? ").strip().lower()
    try:
        distance = float(input("enter the distance (e.g 5.0/ 6.3): "))
    except ValueError:
        print("invalid number.please enter a valid numerical value")
    
    if unit == "miles":
        converted_distance = round(distance * 1.60934, 2)
        print(f"{distance} miles is equal to {converted_distance * 1.60934} kilometers")
    elif unit == "kilometers":
        converted_distance = round(distance / 1.60934, 2)
        print(f"{distance} kilometers is equal to {converted_distance / 1.60934} miles")
    else:
        print("invalid unit. please enter either miles or kilometers")

# temperature converter
def temperature_converter():
    unit = input("Is the temperature in Celsius or Fahrenheit? ").strip().lower()
    try:
        temperature = float(input("Enter the temperature (e.g 5.0/ 60.3): "))
    except ValueError:
        print("Invalid Number.Please enter a valid numerical value")
    
    if unit == "celsius":
        converted_temperature = round((temperature * 9/5) + 32, 2)
        print(f"{temperature} degrees Celsius is equal to {converted_temperature} degrees Fahrenheit")
    elif unit == "fahrenheit":
        converted_temperature = round((temperature - 32) * 5/9, 2)
        print(f"{temperature} degrees Fahrenheit is equal to {converted_temperature} degrees Celsius")
    else:
        print("invalid unit. please enter either celsius or fahrenheit")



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
    unit = input("is the time in hours or minutes? ").strip().lower()
    try:
        time = float(input("enter the time (e.g 5.0/ 60.3): "))
    except ValueError:
        print("invalid number. please enter a valid numerical value")
    
    if unit == "hours":
        converted_time = round(time * 60, 2)
        print(f"{time} hours is equal to {converted_time} minutes")
    elif unit == "minutes":
        converted_time = round(time / 60, 2)
        print(f"{time} minutes is equal to {converted_time} hours")
    else:
        print("invalid unit. enter either hours or minutes")

# main loops
def main():
    print("measurements converter")
    while True:
        print("select the type of conversion you want to perform\n")
        print("1. distance converter\n2. temperature converter\n3. weight converter\n4. volume converter\n5. time converter\ntype q to quit.\n")
        measurement_type = input("Enter the number of conversion you want to perform (e.g 1/ 2/ 3/ 4 or Q to quit): ").strip()
        
        if measurement_type == "1":
            distance_converter()
        elif measurement_type == "2":
            temperature_converter()
        elif measurement_type == "3":
            weight_converter()
        elif measurement_type == "4":
            volume_converter()
        elif measurement_type == "5":
            time_converter()
        elif measurement_type.lower() == "q":
            print("thank you for using the Units of measurement converter program calculator")
            break
        else:
            print("invalid option. please enter a valid input (e.g 1/ 2/ 3/ 4/ 5 or q to quit)")

if __name__ == "__main__":
    main()