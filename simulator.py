print(f"--------------------------------\n Seja bem vindo(a) ao MyBank \n SIMULADOR DE EMPRÉSTIMO \n--------------------------------\n")

while True:
    clienteAtivo = str(input(f"Você já é nosso cliente? s/n:\n"))
    serasaScore = float(input(f"Digite seu Serasa Score:\n"))
    valorEmprestimo = float(input(f"Valor desejado para o empréstimo: \n"))
    qtdeParcelas = int(input(f"Quantidade de parcelas: \n"))
    seguroDesemprego = str(input(f"Deseja incluir um seguro desemprego no seu empréstimo: s/n: \n"))

    tarifa = 35.00 # valor da tarifa
    taxa = 0

    if serasaScore > 0 and clienteAtivo.lower() in {"n","não","nao"}:
        valorNaocliente = valorEmprestimo - tarifa


        if serasaScore > 0 and serasaScore <=299:
            taxa = 0.2 # Vinte porcento
        elif serasaScore >= 300 and serasaScore <=499:
            taxa = 0.15 # Quinze porcento
        elif serasaScore >= 500 and serasaScore <=699:
            taxa = 0.1 # Dez porcento
        elif serasaScore >= 700 and serasaScore <=1000:
            taxa = 0.05 # Cinco porcento
    elif clienteAtivo.lower() in {"s","sim"} and serasaScore > 0:
        taxa = 0.3 # Três porcento    
        
    playagain = str(input("Deseja realizar outra simulação? s/n"))
    if playagain.lower() in {'n','não','nao'}:
        print("Programa encerrado")
        break