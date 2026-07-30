def criar_baralho():
    gabarito = ["Nome", "Velocidade (km/h)", "Tanque (litros)", "Ano"]

    baralho = [  
    ["Toyota Yaris Cross", 175, 36, 2024],
    ["Ferrari F40", 324, 120, 1987],  
    ["Lamborghini Aventador", 350, 90, 2011],  
    ["Bugatti Chiron", 420, 100, 2016],  
    ["Porsche 911", 310, 64, 2023],  
    ["McLaren P1", 350, 72, 2013],  
    ["Audi R8", 330, 83, 2021],  
    ["BYD Song Plus", 170, 60, 2023] ]

    return gabarito, baralho

def embaralhar_e_distribuir(baralho):
    mao_jogador1 = []
    mao_jogador2 = []

    random.shuffle(baralho) 

    for i in range(len(baralho)):
        if i % 2 == 0:
            mao_jogador1.append(baralho[i])
        else:
            mao_jogador2.append(baralho[i])

    return mao_jogador1, mao_jogador2

def exibir_carta(carta, gabarito):
    print("----- Carta -----")
    print("Carro:", carta[0])
    for i in range(1, len(carta)):
        print(i, "-", gabarito[i] + ":", carta[i])
    print("-----------------")

def escolher_atributo_humano(carta, gabarito):
    print("Escolha um atributo:")
    for i in range(1, len(gabarito)):
        print(i, "-", gabarito[i])
    
    escolha = int(input("Digite o nÃºmero: "))
    
    while escolha < 1 or escolha > len(gabarito) - 1:
        print("OpÃ§Ã£o invÃ¡lida!")
        escolha = int(input("Digite o nÃºmero: "))
    
    return escolha

def escolher_atributo_computador(carta):
    melhor_indice = 1

    for i in range(2, len(carta)):
        if carta[i] > carta[melhor_indice]:
            melhor_indice = i

    return melhor_indice

def comparar_atributos(carta1, carta2, indice):
    if carta1[indice] > carta2[indice]:
        return 1
    elif carta2[indice] > carta1[indice]:
        return 2
    else:
        return 0
    
def resolver_rodada(mao1, mao2, monte_espera, indice, vencedor):
    carta1 = mao1.pop(0)
    carta2 = mao2.pop(0) 

    if vencedor == 1:
        mao1.append(carta1)
        mao1.append(carta2)
        for carta in monte_espera:
            mao1.append(carta)
        monte_espera.clear()

    elif vencedor == 2:
        mao2.append(carta1)
        mao2.append(carta2)
        for carta in monte_espera:
            mao2.append(carta)
        monte_espera.clear()

    else:
        monte_espera.append(carta1)
        monte_espera.append(carta2)

def jogar_partida(mao1, mao2, gabarito, modo):
    monte_espera = []
    rodada = 1
    vez = 1

    while len(mao1) > 0 and len(mao2) > 0:
        print(f"\n===== Rodada {rodada} =====")
        print("Jogador 1:", len(mao1), "cartas")
        print("Jogador 2:", len(mao2), "cartas")

        if modo == 1:  
            if vez == 1:
                exibir_carta(mao1[0], gabarito)
                indice = escolher_atributo_humano(mao1[0], gabarito)
                print("\nCarta do adversÃ¡rio:")
                exibir_carta(mao2[0], gabarito)
            else:
                indice = escolher_atributo_computador(mao2[0])
                print(f"Computador escolheu: {gabarito[indice]}")
                print("\nSua carta:")
                exibir_carta(mao1[0], gabarito)
                print("\nCarta do computador:")
                exibir_carta(mao2[0], gabarito)
            vencedor = comparar_atributos(mao1[0], mao2[0], indice)
            resolver_rodada(mao1, mao2, monte_espera, indice, vencedor)

        else:  
            if vez == 1:
                print("--- Vez do Jogador 1 ---")
                exibir_carta(mao1[0], gabarito)
                indice = escolher_atributo_humano(mao1[0], gabarito)
                print("\nCarta do Jogador 2:")
                exibir_carta(mao2[0], gabarito)
                vencedor = comparar_atributos(mao1[0], mao2[0], indice)
                resolver_rodada(mao1, mao2, monte_espera, indice, vencedor)
            else:
                print("--- Vez do Jogador 2 ---")
                exibir_carta(mao2[0], gabarito)
                indice = escolher_atributo_humano(mao2[0], gabarito)
                print("\nCarta do Jogador 1:")
                exibir_carta(mao1[0], gabarito)
                vencedor = comparar_atributos(mao2[0], mao1[0], indice)
                resolver_rodada(mao2, mao1, monte_espera, indice, vencedor)

        if vencedor == 1:
            print("Jogador 1 venceu a rodada!")
            vez = 1
        elif vencedor == 2:
            print("Jogador 2 venceu a rodada!")
            vez = 2
        else:
            print("Empate! Cartas vÃ£o pro monte de espera.")

        rodada += 1

    if len(mao1) > 0:
        print("\nJogador 1 venceu o jogo!")
    else:
        print("\nJogador 2 venceu o jogo!")

def menu():
    while True:
        print("\n===== SUPER TRUNFO =====")
        print("1 - Single Player")
        print("2 - Multiplayer")
        print("3 - Sair")

        opcao = int(input("Escolha: "))

        if opcao == 1 or opcao == 2:
            gabarito, baralho = criar_baralho()
            mao1, mao2 = embaralhar_e_distribuir(baralho)
            jogar_partida(mao1, mao2, gabarito, opcao)

        elif opcao == 3:
            print("AtÃ© logo!")
            break
        
        else:
            print("OpÃ§Ã£o invÃ¡lida!")

menu()
