#Sistema de estoque

estoqueInicial = float(input("Digite a quantidade inicial de produtos em estoque: "))
while True:
    
    
    acao = input("Digite se você quer vender, repor ou sair: ")

    if acao == "vender":
        quantidade = float(input("Digite o valor da baixa: "))
        estoqueFinal = (estoqueInicial - quantidade)
        estoqueInicial = estoqueFinal
        print(estoqueFinal)
    elif acao == "repor":
        quantidade = float(input("Digite o valor de reposição: "))
        estoqueFinal = (estoqueInicial + quantidade)
        estoqueInicial = estoqueFinal
        print(estoqueFinal)
    elif acao == "sair":
        print("Encerrando controle de estoque: ")
        break
    else:
        print("Comando inválido.")







        
        



