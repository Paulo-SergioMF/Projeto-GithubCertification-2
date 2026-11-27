numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

adicao = numero1 + numero2
subtracao = numero1 - numero2
multiplicacao = numero1 * numero2

print(f"Adição: {adicao}")
print(f"Subtração: {subtracao}")
print(f"Multiplicação: {multiplicacao}")

if numero2 == 0:
    print("Divisão: não é possível dividir por zero")
else:
    divisao = numero1 / numero2
    print(f"Divisão: {divisao}")