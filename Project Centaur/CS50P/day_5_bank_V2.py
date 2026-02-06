def money_maker (greeting: str) -> str:
    """
    Validates the greeting accordingly to its start.
    """
    if greeting.strip().lower().startswith("hello") == True:
        return "$0"
    elif greeting.strip().lower().startswith("h") == True:
        return "$20.00"
    else:
        return "$100.00"
greeting = input("Please, type a greeting: ")
print(money_maker(greeting))
"""
# Limpa apenas uma vez (Eficiência)
clean_greeting = greeting.strip().lower() 

if clean_greeting.startswith("hello"):
    # ...
"""