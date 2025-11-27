nome = input("Digite seu nome: ")
print("Bem vindo, " + nome + ".")
n1 = float(input("Digite sua primeira nota: "))
n2 = float(input("Digite sua segunda nota: "))
if (n1+n2)/2 >= 7 and (n1+n2)/2 <= 10:
    print("Aprovado")
elif (n1+n2)/2 < 7 and (n1+n2)/2 >= 5:
    print("Recuperação")
elif (n1+n2)/2 < 5:
    print("Reprovado")
else:
    print("###Erro###")