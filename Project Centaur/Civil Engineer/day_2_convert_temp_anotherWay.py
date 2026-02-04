def convert_meters_to_feet(number_meter: float) -> float:
    """
    The following function converts meters to feet.
    """
    number_ft = number_meter*3.28084
    return number_ft

number_meter = float(input('Type the value you want to convert (m -> ft): '))
while number_meter < 0:
    number_meter = float(input("Please, type value >= 0 you want to convert (m -> ft): "))
number_ft = convert_meters_to_feet(number_meter)

print(f"{number_meter:.2f}m is equivalent to {number_ft:.2f}ft.")


def convert_celsius_to_fahrenheit(number_C: float) -> float:
    """
    The following function converts C° to F°.
    """
    number_F = (number_C*1.8 + 32)
    return number_F

number_C = float(input('Type the value you want to convert (C° -> F°): '))
number_F = convert_celsius_to_fahrenheit(number_C)
print(f"{number_C}C° is equivalent to {number_F}F°.")
