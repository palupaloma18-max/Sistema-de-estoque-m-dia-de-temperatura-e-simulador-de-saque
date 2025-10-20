#Simulador de saque eletrônico

print("Bem-vindo banco!")
print("Notas disponíveis para saque: R$100, R$50, R$20 e R$10")
print("----------------------------------------------")

#Validação de valor
while True:
    valSaque = int(input("Digite o valor para saque (mínimo 10 reais): "))
    
    if valSaque < 10:
        print("O valor digitado não é permitido. Saque mínimo de 10 reais.")
    
    elif valSaque % 10 != 0:
        print("Valor inválido! Por favor, repita a escolha mediante as notas disponíveis para saque: R$100, R$50, R$20 e R$10:")

    print(f"Valor para saque {valSaque}. Escolha a quantidade de notas: ")   

    qtd_100 = int(input("Quantas notas de R$100:"))
    qtd_50 = int(input("Quantas notas de R$50:"))
    qtd_20 = int(input("Quantas notas de R$20:"))
    qtd_10 = int(input("Quantas notas de R$10:" ))

    total = (qtd_100 * 100) + (qtd_50 * 50) + (qtd_20 * 20) + (qtd_10 * 10)

    if total == valSaque:
        print("\nSaque realizado com sucesso ")
        break
    else:
        print(f"\nErro: A soma das notas não corresponde ao valor de R${valSaque} pedido para saque. O valor digitado foi {total}.")
        print("Tente novamente.\n")
    

    

