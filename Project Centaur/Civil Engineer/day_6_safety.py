def main() -> str:
    """
    Takes the value of load and resistance and classifies accordingly of its level of danger.
    """
    resistance = float(input("Type the value of the Resistance: "))
    load = float(input("Type the value of the Load: "))
    fs = calc(resistance, load)
    if fs < 1.0:
        print(f"FS = {fs:.2f}: CRITICAL")
    elif 1.0 <= fs < 1.5:
        print(f"FS = {fs:.2f}: WARNING") 
    else:
        print(f"FS = {fs:.2f}: SAFE")
def calc(x , y) -> float:
    """
    Recieve the values of the Resistance and the Load and return the value of the FS(Security Factor).
    """
    return x/y
main()