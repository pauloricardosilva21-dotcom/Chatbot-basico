import time

print("===============================")
print("BEM VINDO A OFICINA DE CHATBOT!")
print("===============================")
time.sleep(1)

# O "Coração" do Bot (Loop que mantém ele vivo)

while True:
    print("\n----------------------------------------------")
    print("Olá! Eu sou o CortatiBot. Como posso te ajudar hoje?" )
    print("1 - Horários de Aulas")
    print("2 - Calendario de Provas")
    print("3 - Falar com a Secretaria")
    print("4 - Desligar o Bot")
    print("\n----------------------------------------------")

    # O "Ouvido" do Bot (Captura o que o usuario digita)
    opcao = input("Digite o número da sua opção: ")

    # O "Cérebro" do Bot (Tomada de descisão)
    if opcao == "1":
        print("\n [CortatiBot]: As Aulas acontecem de Segunda a Sexta")
        time.sleep(2)

    elif opcao == "2":
        print("\n [CortatiBot]: As semanas de prova serão na primeira semana de julho")
        time.sleep(1)

    elif opcao == "3":
        print("\n [CortatiBot]: Para falar com a secretaria, ligue para (44 9999-9999)")
        time.sleep(1.5)

    elif opcao == "4":
        print("\n [CortatiBot]: Desligando o sistema...")
        time.sleep(1)
        break 

    else:
        print("\n [CortatiBot]: Essa opção não existe!")
        time.sleep(5)