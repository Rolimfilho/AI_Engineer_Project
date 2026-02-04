"""
Tarefa C: Making Faces

O que fazer: Crie uma função chamada convert que aceita uma string e substitui :) por 🙂 e :( por 🙁. Depois, crie uma função main para testar.
"""
def convert_smile (face: str) -> str:
    """
    This function converts this string ":)" into an emoji of smiling face.
    """
    return face.replace(":)", "🙂")
def convert_sad (face: str) -> str:
    """
    This function converts this string ":(" into an emoji of sad face.
    """
    return face.replace(":(", "🙁")
def main() -> str:
    """
    This function ask the user to type an smiling or sad face with the keyboard.
    """
    face = input("Type a smiling or a sad face e.g:\":)\" or \":(\": ")
    while face != ":)" and face != ":(":
        face = input("This is not a valid answer, please type a smiling or a sad face e.g:\":)\" or \":(\": ")
    if face == ":)":
        print(convert_smile(face))
    else:
        print(convert_sad(face))
main()