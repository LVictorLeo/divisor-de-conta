
#valor da conta
while True:         # começa o laço de repetição para pedir o valor total
    valor_total_conta = float(input(f"\nMe Diga qual foi o valor total da conta: "))#pede valor total
    confirmação = input (f"O valor {valor_total_conta} esta correto? (s/n)")        #Confirma o valor
    if confirmação == "s":  # se 's' para a repetição se 'n' repete
        break
    
#Adicionar gorjeta ou não
gorjeta = valor_total_conta * 10 / 100
print(f"\nA gorjeta deu {gorjeta}")

confirmação_gorjeta = input(f"gostaria de adicionar os 10 % de gorjeta a conta? (s/n)")
if confirmação_gorjeta== "s":
    valor_total_conta += gorjeta
    print (f"\nO valor total ficou: {valor_total_conta}")
else:
    print(f"\nA gorjeta não foi adicionada")

# Quantidade de pessoas que iram pagar
while True:
    quantidade_de_pessoas = int(input("\nQuantas pessoas sera dividido a conta?:"))
    confirmação_divisao = input(f"\nEsta certo a quantidade de pessoas que iram pagar? (s/n)")
    if confirmação_divisao == "s":
        divisao_a_pagar = valor_total_conta / quantidade_de_pessoas
        print(f"\nO valor para {quantidade_de_pessoas} pessoas a pagar ficou: {divisao_a_pagar:.2f}")
        break

