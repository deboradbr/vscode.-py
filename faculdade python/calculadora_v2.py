# Variável de controle da saída
saida = ""

# Funções básicas solicitadas
def adicao(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return "Não foi possível realizar a divisão por 0"
    return a / b

# Função calculadora principal
def calculadora(num1, num2, operacao):
    operacao = operacao.lower()

    if operacao == "+" or operacao == "soma":
        return adicao(num1, num2)

    elif operacao == "-" or operacao == "subtracao":
        return subtracao(num1, num2)

    elif operacao == "*" or operacao == "multiplicacao":
        return multiplicacao(num1, num2)

    elif operacao == "/" or operacao == "divisao":
        return divisao(num1, num2)

    else:
        return "Operação inválida!"

# Loop principal
while saida.lower() != "n":
    print("\n--- Calculadora v2 ---")

    # Entrada dos números
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    # Operação desejada
    operacao = input("Digite a operação (+, -, *, / ou nome): ")

    # Chamada da função calculadora
    resultado = calculadora(num1, num2, operacao)

    # Exibir resultado
    print("Resultado da operação:", resultado)

    # Perguntar se deseja continuar
    saida = input("Deseja continuar? (S/N): ")
