"""
Tarefa A: Indoor Voice

O que fazer: Um programa que recebe um input do usuário (gritando, em CAPS LOCK) e o exibe totalmente em letras minúsculas.

Dica Staff: Use o método .lower().
# o codigo abaixo foi sugerido pelo Mentor Gemini
def uncapitalize(phrase: str) -> str:
"""
    #Converts any input text to lowercase (Indoor Voice).
"""
    return phrase.lower()

# Main Execution
user_input = input("Type a phrase for indoor voice: ")
print(uncapitalize(user_input))

"""
def uncapitalize(phrase: str) -> str:
    """
    This function uncapitalize the phrase that the user's type
    """
    return phrase.lower()
phrase = input("Type a prhase that you want do uncapitalize: ")
print(uncapitalize(phrase))