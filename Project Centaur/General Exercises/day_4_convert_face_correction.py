"""

"""
def convert(face: str) -> str:
    """
    This function converts this strings ":)" and ":(" into emojis of smiling and sad face respectively and return it.
    """
    return face.replace(":(","🙁").replace(":)","🙂")
    
def main() -> None:
    """
    This function ask the user to type a phrase that contain a smiling or sad face and use the 'convert' function to convert some strings into emojis, and print it.
    """
    phrase = input("Type a phrase which include a smiling or a sad face e.g:\":)\" or \":(\": ")
    print(convert(phrase))
        
main()