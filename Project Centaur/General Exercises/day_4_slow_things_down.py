"""
Tarefa B: Playback Speed

O que fazer: Um programa que recebe uma frase e substitui todos os espaços por três pontos (...), como se fosse um vídeo em velocidade reduzida.

Dica Staff: Use o método .replace(" ", "...").
"""
def slow_things_down(phrase: str) -> str: 
    """
    This function replaces " "(spaces) with "..."(ellipses).
    """
    return phrase.replace(" ", "...")
phrase = input("Type the prhase you want to slow down: ")
print(slow_things_down(phrase))