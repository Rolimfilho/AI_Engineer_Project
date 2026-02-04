"""
🏗️ Task Day 3: Automated Slump Test Validator
Objetivo: Praticar Lógica de Decisão, Fail-Fast e Tratamento de Dados.

O Problema: O software deve receber o valor do abatimento (Slump) de um concreto em milímetros (mm) e classificar sua consistência conforme a lógica de engenharia.

Fail-Fast: Se for negativo, avise e pare (ou use seu while para pedir de novo!).

A Lógica (Regras de Negócio):

Slump < 10: "Error: Mixture too dry (Inadequate)".

10 a 50: "Low Consistency (Vibrated Pavement)".

51 a 100: "Medium Consistency (Beams and Columns)".

> 100: "High Consistency (Excessive fluidity)".

Estrutura: Use Docstrings e Type Hints igual você fez agora.

Dica de Lógica: Lembre-se que input() retorna string. Você precisará converter para int ou float antes de comparar.

Requisitos Técnicos (Staff):

Fail-Fast Pattern: A primeira coisa que seu código deve fazer é checar se o valor é negativo. Se for, imprima uma mensagem de erro e pare a execução.

Match-Case (Opcional): Se você já assistiu à aula 1 do CS50P e se sentir confortável, tente usar o match do Python 3.10+, senão use if/elif/else.

Naming: Use nomes de variáveis em inglês (ex: slump_value, result_message). """

def slump(slump_value: float) -> str:
    """
    This function classifies the slump test in some categories, according to its application.
    """
    if slump_value < 10:
        return "Mixture too dry (Inadequate)."
    elif 10 <= slump_value <= 50:
        return "Low Consistency (Vibrated Pavement)."
    elif 50 < slump_value <= 100:
        return "Medium Consistency (Beams and Columns)."
    else:
        return "High Consistency (Excessive fluidity)."
slump_value = float(input("Type the result of the slump test (in mm): "))
while slump_value < 0:
    slump_value = float(input("Type a valid value for the result of the slump test (in mm): "))
print(slump(slump_value))