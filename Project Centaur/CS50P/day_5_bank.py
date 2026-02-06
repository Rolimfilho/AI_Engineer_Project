def money_maker (greeting_start, first_letter: str) -> str:
    """
    Validates the greeting accordingly to its start.
    """
    if greeting_start == True:
        return "Sorry, you got nothing."
    elif first_letter == True:
        return "You got $20.00."
    else:
        return "Congrats, you got $100.00."
greeting = input("Please, type a greeting: ")
greeting_start = greeting.strip().lower().startswith("hello")
first_letter = greeting.strip().lower().startswith("h")
print(money_maker(greeting_start, first_letter))