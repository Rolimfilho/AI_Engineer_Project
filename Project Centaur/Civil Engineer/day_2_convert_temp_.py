"""🧪 Task Day 2: International Unit Converter
Objetivo: Praticar Funções, Tipagem e Documentação.

O Problema: Você está em uma obra com uma equipe americana. Eles te dão medidas em metros e temperaturas em Celsius, mas precisam dos dados em pés (feet) e Fahrenheit.

Requisitos Técnicos (Staff):

Crie uma função chamada convert_meters_to_feet(meters: float) -> float.

Crie uma função chamada convert_celsius_to_fahrenheit(celsius: float) -> float.

Docstrings: Cada função deve ter uma explicação entre """ """ logo abaixo da definição.

Type Hints: Use as setas -> e os dois pontos : para indicar os tipos.

Interface: No final do script, use o input() para pedir os valores ao usuário e exiba o resultado com 2 casas decimais. """

def convert_meters_to_feet(number_meter):
    number_ft = round(number_meter*3.28084,2)
    return f"{number_meter}m is equivalent to {number_ft}ft."

print(convert_meters_to_feet(float(input('Type the numvalue ber you want to convert (m -> ft): '))))

def convert_celsius_to_fahrenheit(number_C):
    number_F = round(number_C*1.8 + 32)
    return f"{number_C}C° is equivalent to {number_F}F°."

print(convert_celsius_to_fahrenheit(float(input('Type the value you want to convert (C° -> F°): '))))


#def saudacao(nome):
#    return f"Olá, {nome}!"

# Chamada da função
#print(saudacao("Mundo"))
