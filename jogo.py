import pygame
import time
import sys


pygame.mixer.init()
pygame.mixer.music.load("trilha_sonora.mp3")  # nome do arquivo
pygame.mixer.music.set_volume(0.1)      # volume (0.0 até 1.0)
pygame.mixer.music.play(-1)             # -1 = loop infinito


def digitar(texto):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(0.05)

texto = "Esse é um projeto desenvolvido por Fellnickz!"
texto_2 = "Aproveite a sua aventura por esse vasto mundo de aventuras e hístorias..." 

digitar(texto)
print()
digitar(texto_2)
print()

def digitar(texto):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(0.005)

print()
print()
digitar("      A          PPPPPP    RRRRRR     OOOOOO   V           V  EEEEEEE  IIIII  TTTTTTT EEEEEEE       SSSSSSS   U      U       A             JJJJJJJ    OOOOOO      RRRRRRR      N     N          A        DDDDDDD           A      ")
digitar("     A A         P     P   R     R   O      O   V         V   E          I      T     E            S       S  U      U      A A                J     O       O    R      R     NN    N         A A       D      D         A A     ")   
digitar("    A   A        P     P   R     R   O      O    V       V    E          I      T     E            S          U      U     A   A               J     O       O    R      R     N N   N        A   A      D      D        A   A"    )
digitar("   AAAAAAA       PPPPPP    RRRRRR    O      O     V     V     EEEE       I      T     EEEE          SSSSSSS   U      U    AAAAAAA              J     O       O    RRRRRRR      N  N  N       AAAAAAA     D      D       AAAAAAA   ")
digitar("  A       A      P         R   R     O      O      V   V      E          I      T     E                    S  U      U   A       A      J      J     O       O    R    R       N   N N      A       A    D      D      A       A  ")
digitar(" A         A     P         R    R    O      O       V V       E          I      T     E             S      S  U      U  A         A      J     J     O       O    R     R      N    NN     A         A   D      D     A         A ")
digitar("A           A    P         R     R    OOOOOO         V        EEEEEEE  IIIII    T     EEEEEEEE      SSSSSSS     UUUU   A           A      JJJJJJ      OOOOOO      R      R     N     N    A           A  DDDDDDD     A           A")
print()
print()









def digitar(texto):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(0.05)

texto_3 = "Em apenas mais uma noite chuvosa qualquer em um vilarejo no extremo norte do Reino de Aldoria..."
texto_4 = "O vilarejo não tinha nome que valesse a pena lembrar. No centro, uma taverna resistia. As paredes de pedra carregavam rachaduras antigas, marcas de incêndios, golpes de armas e mãos humanas tentando sobreviver ao frio por gerações."
texto_5 = "O letreiro pendurado balançava com o vento, rangendo em um som constante, quase irritante."
texto_6 = "O Último suspiro."
texto_7 = "Um nome honesto."
texto_8 = "Dentro, o calor era denso. "
texto_9 = "Diante da porta estava um jovem mago, seu nome era Zucick."
texto_10 = "Ele exitava em atravessar aquela porta. "
texto_010 = "Seus pés doíam. Suas mãos estavam dormentes. O corpo carregava marcas que não eram visíveis. Chicotes que não deixavam cicatriz. Ordens sussurradas como leis divinas. O medo constante de respirar errado."
texto_11 = "Até que deixou seu medo de lado e entrou"
texto_12 = "creeek"
texto_13 = ". . ."
texto_14 = "A madeira fria sob seus pés denunciou cada passo. Alguns olhares se levantaram imediatamente. Outros demoraram, mas chegaram. Não era difícil reconhecê-lo. Roupa suja. Postura encolhida. Olhos atentos demais. Alguém acostumado a obedecer."
texto_15 = "Um homem murmurou. Outro cuspiu no chão."
texto_16 = "Zurick ignorou. Aprendera cedo que responder só piorava."
texto_17 = "O balcão parecia distante demais. Cada passo era uma decisão. Cada respiração, um risco."
texto_18 = "O taberneiro o encarou como se estivesse avaliando um animal doente." 
texto_19 = " — Não vendemos fiado. A resposta veio plana, uma voz monótona e arrastada que parecia querer acabar com a conversa antes mesmo de começar."
texto_20 = "Um homem de armadura escura estava sentado sozinho, afastado da lareira, como se não precisasse de calor. O capacete escondia tudo. A máscara era lisa, antiga, com símbolos quase apagados pelo tempo. Os olhos vermelhos observavam o ambiente com paciência incômoda, como alguém que já viu aquele tipo de lugar centenas de vezes."
texto_21 = "— Uma bebida quente para o garoto. a voz disse. Velha. Cansada. Pesada de memórias. — E silêncio."
texto_22 = "O taberneiro vira-se para você e diz. — Temos leite, água e rum."

digitar(texto_3)
print()
digitar(texto_4)
print()
digitar(texto_5)
print()
digitar(texto_6)
print()
digitar(texto_7)
print()
digitar(texto_8)
print()
digitar(texto_9)
print()
digitar(texto_10)
print()
digitar(texto_010)
print()
digitar(texto_11)
print()
digitar(texto_12)
print()
digitar(texto_13) 
print()
digitar(texto_14)
print()
digitar(texto_15)
print()
digitar(texto_16)
print()
digitar(texto_17)
print()
digitar(texto_18)
print()
digitar(texto_19)
print()
digitar(texto_20)
print()
digitar(texto_21)
print()
digitar(texto_22)
print()

while True:
    bebida = input("Qual bebida você escolhe? água / leite / rum: ").lower()

    if bebida == "agua" or bebida == "água":
        digitar("Você ganha seu copo com água e o tomou.")
        print()
        break

    elif bebida == "leite":
        digitar("Você ganhou seu copo de leite e o toma.")
        print()
        break

    elif bebida == "rum":
        digitar("O taberneiro nega por você se parecer jovem e manda escolher outra opção.")
        print()

    else:
        digitar("Opção inválida. Escolha novamente.")

def digitar(texto):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(0.05)

texto_23 = "O som de uma moeda rolando pelo balcão quebrou o silêncio que estava no ar."

digitar(texto_23)
print()

while True:
    obrigado = (input("Gostaria de agradecer o homem de máscara que pagou sua bebida?  sim / não: ")).lower()

    if obrigado == "sim":
        descricao = (input("Descreva como gostaria de agradecer: "))
        
        digitar(f"—{descricao}. Disse Zucick, sentindo uma chama de gratidão em seu peito.")
        print()
        digitar("O homem de máscara observa você por alguns segundos...")
        print()
        digitar("Então ele acena lentamente com a cabeça.")
        print()
        break
    elif obrigado == "não" or obrigado == "nao":
        digitar("Zurick prefere se manter em silêncio.")
        print()
        break
    else:
        digitar("Opção invalida. Escolha sim ou não.")
        print()

texto_24 = "Na mesa próxima a lareira, um jovem da familia real se sentava."
texto_25 = "Matthew Blackwood, era seu nome."
texto_26 = "Fingia não observar, mas observava tudo. A mão estava perto demais da espada. Ele odiava tavernas. Odiava aquele tipo de gente. Mas odiava ainda mais a sensação de estar longe do castelo, longe do nome que carregava como uma sombra pesada demais." 
texto_27 = "Ele percebeu os detalhes que outros ignoravam. A postura do homem mascarado. A calma excessiva. O jeito que a mão descansava perto da espada, não por medo, mas por hábito."
texto_28 = "—Ele luta. pensou. —E muito."
texto_29 = "Uma jovem chamada Agnes estava sentada sozinha, contando moedas lentamente, mais por hábito do que necessidade. O cabelo ruivo escapava do capuz. Ela percebeu Zurick antes de todos. Reconheceu o olhar. Reconheceu o medo que não grita."
texto_30 = "—Tem gente boa nesse mundo ainda. murmurou. —Ou pelo menos gente cansada demais pra ignorar."
texto_31 = "O tempo passou. Copos foram esvaziados. Histórias antigas surgiram e morreram na mesma frase. A neve continuava caindo."

digitar(texto_24)
print()
digitar(texto_25)
print()
digitar(texto_26)
print()
digitar(texto_27)
print()
digitar(texto_28)
print()
digitar(texto_29)
print()
digitar(texto_30)
print()
digitar(texto_31)

texto_32 = "Quando o clima de tensão ia embora junto de garrafas vazias."
texto_33 = "Então a porta abriu de novo."
texto_34 = "Uma forte rajada de frio entrou por aquela porta."
texto_35 = "Três homens pisaram na taverna como se fossem donos do chão. As roupas eram grossas, marcadas por símbolos antigos costurados à mão. Marcas de um norte mais cruel. Olhos atentos demais. Sorrisos fáceis demais."
texto_36 = "Um deles olhou diretamente para Zurick."
texto_37 = "—Achamos."

print()
digitar(texto_32)
print()
digitar(texto_33)
print()
digitar(texto_34)
print()
digitar(texto_35)
print()
digitar(texto_36)
print()
digitar(texto_37)
print()

while True: 
    acao = (input("Gostaria de tentar atacá-los com sua mágia?  sim / não:  ")).lower()

    if acao == "sim":
        magia = (input("Qual das suas mágias você gostaria de usar? Mágia de fogo / Feixe de mana / Invocar um dragão léndario: "))
    if magia == "Mágia de fogo" or  magia == "Magia de fogo" or magia == "mágia de fogo" or "magia de fogo":
        digitar("Zurick estende seu cajado para conjurar uma Mágia de fogo para atacar os homens.")
        print()
        digitar("Uma chama vermelha surge na ponta do cajado.")
        print()
        digitar("As mãos de Zurick começam a tremer e nada acontece. . .")
        print()
        break
    elif magia == "Feixe de mana":
        digitar("Zurick estende seu cajado para conjurar um Feixe de mana para atacar os homens.")
        print()
        digitar("Um feixe azul surge na ponta do cajado.")
        print()
        digitar("As mãos de Zurick começam a tremer e nada acontece. . .")
        print()
        break
    elif magia == "Invocar um dragão lendário": 
        digitar("Zurick não sabe essa mágia.")
        print()
        digitar("Nada acontece. . .")
        print()
        break
    else: 
        digitar("Essa mágia não existe.")
        print()
    
    if acao == "não":
        digitar("Zurick decide não atacar.")
        print()
        break
    else:
        digitar("Resposta inválida!")

digitar("aaaaa")


    

