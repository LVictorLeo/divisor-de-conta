
# Pede valor total da conta e confirma se o valor esta correto
while True:         # começa o laço de repetição para pedir o valor total
    valor_total_conta = float(input(f"\nMe Diga qual foi o valor total da conta: ").replace(",", "."))#pede valor total
    confirmação = input (f"O valor {valor_total_conta} esta correto? (s/n)").strip().lower()        #Confirma o valor
    if confirmação == "s":  # se 's' para a repetição se 'n' repete
        break


# Pergunta se deseja adicionar gorjeta e quantos %
percentual_gorjeta = float(input(f"\nDiga quantos % de gorjeta deseja adicionar a conta: (Caso não queira, digite 0) ").replace(",", "."))
if percentual_gorjeta > 0:
    gorjeta = valor_total_conta * percentual_gorjeta / 100
    valor_total_conta += gorjeta
    print(f"\nO valor total da conta com {percentual_gorjeta}% de gorjeta ficou: {valor_total_conta:.2f}")


# Pede a quantidade de pessoas que irão dividir a conta e confirma se o valor esta correto
while True:
    quantidade_de_pessoas = int(input("\nQuantas pessoas sera dividido a conta?:"))
    if quantidade_de_pessoas <= 0:
            print("\nA quantidade de pessoas deve ser maior que zero. Tente novamente.")
            continue
    confirmação_divisao = input(f"\nEsta certo a quantidade de pessoas que iram pagar? (s/n)").strip().lower()
    if confirmação_divisao == "s":
        divisao_a_pagar = valor_total_conta / quantidade_de_pessoas
        print(f"\nO valor para {quantidade_de_pessoas} pessoas a pagar ficou: {divisao_a_pagar:.2f}")
        break

