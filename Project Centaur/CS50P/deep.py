def forty_two(answer: str) -> None:
    """
    This function chooses if the answer of the user is correct or not.
    """
    if answer == "42" or answer == "forty-two" or answer == "forty two":
        print("Yes")
    else:
        print("No")
forty_two(input("What is the answer for the GREATEST QUESTION OF LIFE? ").strip().lower())