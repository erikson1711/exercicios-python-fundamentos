peso = float(input("Digite o seu peso em kg: "))
altura = float(input("Digite a sua altura em metros (ex: 1.76): "))

imc = peso / (altura * altura)

print(f"IMC = {imc:.2f}")