import sys    #Opa, comecei o meu trabalho aqui importando duas bibliotecas No que aprendi no curso da hashtag 
import time    # usei de cada biblioteca uma funçao pq agrega mais ao meu trabalho         

print("Eu estou funcionando\nDigite 0 para sair em qualquer momento\nObrigado e aproveite")

nome = input("Digite seu nome: ")

if nome == "0":
    sys.exit()#deixei a função zero caso ele queira, em qualquer momento, desligar o sistema.

print(f"O programa começou...Olá {nome};)")
print(f"esse programa tem o obejetivo de automatizar 4 tarefas")
while True:#Esse vai ser o primeiro loop porque eu quero que o menu principal seja fixo .
    print(f" 1-operação de conjuntos \n 2-poerações Matematicas\n3-operaçoes em Zn n \n\n4-DESAFIO\n{nome}faça sua escolha a opçao  ")
#Bem aqui eu crio e dou oportunidade para o usuário ter um menu principal onde ele tera acesso a todas as opçoes do tralho e vai poder ir e voltar nas operações que ele quer fazer.
# Além disso, foi um menu interativo: colhi o nome da pessoa  
    escolha= input(":")

    if escolha == "0":
        print(f"Ate logo {nome}.")
        sys.exit()  

    match escolha:
        case "1":
                print(f"{nome} voce optou pela 1")
                print(f"Agora iremos escolher os conjuntos que vamos trabalhar {nome}.\nAlias a função 0 foi desativada por enquanto.")
                while True:
#Bem caso ele escolha essa opção, o usuário terá outro menu interativo onde ele vai poder:
#escolher os conjuntos
#trocar os conjuntos
#fazer as operações de conjuntos
                    voltar_menu_principal = False
                    conjunto_a = set(input("Digite os elementos do conjunto A separados por espaço: ").split())#Set é uma variável que está diretamente relacionada a conjuntos. Ele cria um modelo de array De conjuntos. . 
                    conjunto_b = set(input("Digite os elementos do conjunto B separados por espaço: ").split())

                    print("\nConjunto A =", conjunto_a)
                    print("Conjunto B =", conjunto_b)

                    resposta = input("\nEstá correto?\n(S = Sim,N = Não,0 = Sair,V = Voltar): ").upper()#Esse "upper" significa que o sistema, sempre que ele coletar a resposta, vai transformar essa resposta em uma letra maiúscula para poder caber nas cases que eu coloquei.

                    match resposta:#O match case é um switch. Ele funciona como uma bifurcação. Essa bifurcação varia pela quantidade de cases que você tem. O case é justamente uma das bifurcações que o usuário pode aderir. 
                        case "S":
                            while True:
                                print("\nEscolha uma operação:\n1 - União\n2 - Interseção\n3 - Diferença A - B\n4 - Diferença B - A\n5 - Produto Cartesiano A x B\n6 - Verificar se A está contido em B\n7 - Verificar se B está contido em A\n8 - Cardinalidade de A\n9 - Cardinalidade de B\n10 - Cardinalidade da União\n11 - Cardinalidade da Interseção\n0 - Encerrar programa\nV - Voltar")
                                operacao = input("Digite a opção: ").upper()
                                match operacao:
                                  #Dentro de cada print eu vou apresentar uma mensagem explicativa ao usuário, além de usar operadores lógicos para entregar a resposta que o usuário pediu para o sistema. 
                                    case "1":
                                        print("União =", conjunto_a | conjunto_b)
                                        time.sleep(2)#Então essa função que eu coloquei foi justamente da biblioteca que eu coloquei lá em cima. Quando eu coloquei meus parentes aqui de cobaia para testar meu programa, eles não conseguiram acompanhar a velocidade do sistema. Então eu deixei um tempinho mostrando a resposta para depois aparecer o outro menu, pra dar oportunidade de eles fazerem outros tipos de cálculos. 
                                        continue#O continue é uma função que faz com que o sistema pare onde está e ele volte pro começo do loop. Ou seja toda vez que ele escolher uma resposta, eu vou entregar essa resposta para o indivíduo e logo depois vou dar oportunidade pra ele poder fazer outras operações com as escolhas que ele fez no loop anterior. 
                                    case "2":
                                        print("Interseção =", conjunto_a & conjunto_b)
                                        time.sleep(2)
                                        continue
                                    case "3":
                                        print("Diferença A - B =", conjunto_a - conjunto_b)
                                        time.sleep(2)
                                        continue
                                    case "4":
                                        print("Diferença B - A =", conjunto_b - conjunto_a)
                                        time.sleep(2)
                                        continue
                                    case "5":
                                        produto = {(a, b) for a in conjunto_a for b in conjunto_b} #Então esse for aqui ele serve justamente pra fazer o plano cartesiano baseado no conjunto A que o indivíduo forneceu e a mesma coisa vai ser feita no segundo for, variando B dentro do conjunto B que o indivíduo também deu. 
                                        print("Produto Cartesiano =", produto)
                                        time.sleep(2)
                                        continue
                                    case "6":
                                        print("A está contido em B?", conjunto_a.issubset(conjunto_b))#issubset() é um método do tipo set que verifica se todos os elementos de um conjunto estão contidos em outro conjunto.
                                        time.sleep(2)
                                        continue
                                    case "7":
                                        print("B está contido em A?", conjunto_b.issubset(conjunto_a))
                                        time.sleep(2)
                                        continue
                                    case "8":
                                        print("Cardinalidade de A =", len(conjunto_a))#len() é uma função nativa que retorna o tamanho de um objeto.
                                        time.sleep(2)                                 #Quando o objeto é um set, len() retorna a quantidade de elementos, isto é, a cardinalidade do conjunto.
                                        continue
                                    case "9":
                                        print("Cardinalidade de B =", len(conjunto_b))
                                        time.sleep(2)
                                        continue
                                    case "10":
                                        print("Cardinalidade da União =", len(conjunto_a | conjunto_b))
                                        time.sleep(2)
                                        continue
                                    case "11":
                                        print("Cardinalidade da Interseção =", len(conjunto_a & conjunto_b))
                                        time.sleep(2)
                                        continue
                                    case "0":
                                        print("\nPrograma encerrado.")
                                        sys.exit()
                                    case "V":
                                        voltar_menu_principal = True#Bem aqui é justamente a parte que eu havia explicado em cima: que eu vou precisar quebrar os dois loops pra ele poder voltar. 
                                        break
                                    case _:
                                        print("Operação inválida.")
                                        time.sleep(2)
                                        continue
                            if voltar_menu_principal:#E aqui a parte fica vazia porque ele assume que esse turno é verdadeiro, já que no comentário de cima é provocado isso. 
                                break
                        case "N":
                            print("\nReiniciando coleta...\n")
                            continue
                        case "0":
                            print(f"\nPrograma encerrado.\nAte logo {nome}.")
                            sys.exit()
                        case "V":
                            break
                        case _:
                            print("\nOpção inválida.\n")
                            continue
        case "2":
            print(f"{nome} voce optou pela 2\nAgora vamos escolher os números.\nAlias a função 0 foi desativada por enquanto.")
            while True:
                voltar_menu_principal = False#olha essa variável que eu criei, `voltar para o menu principal`, é importante para uma outra função que eu vou criar de case, que é a função `voltar`. Por quê? Porque o indivíduo vai optar por essa opção quando ele já terminou de fazer todas as projeções que ele desejava com o valor que ele colocou.
#Quando ele fizer isso, eu vou ter que quebrar o loop da opção que ele escolheu. Quando ele quebrar esse loop, ele vai tornar essa variável verdadeira. Quando ela for verdadeira dentro do meu loop, ela vai quebrar, ou seja, vai fazer ele retornar ao menu principal. E não vai deixar ele preso no primeiro loop que ele tinha optado. Ou seja, irá quebrar o loop da coleta e o loop das operações. 
                numero_1 = int(input("Escreva o primeiro número: "))
                numero_2 = int(input("Escreva o segundo número: "))
                print(f"\nNúmero 1 = {numero_1}")
                print(f"Número 2 = {numero_2}")
                resposta = input(f"\nEstá correto{nome}?\n(S = Sim,N = Não,0 = Sair,V = Voltar): ").upper() 
                match resposta:
                    case "S":
                        while True:
                            print("\nEscolha uma operação:\n1 - Divisão inteira\n2 - Resto da divisão\n3 - MDC (Algoritmo de Euclides)\n4 - MMC\n0 - Encerrar programa\nV - Voltar")
                            operacao = input("Digite a opção: ").upper()
                            match operacao:#Bem aqui novamente, dentro de cada print, eu vou apresentar uma mensagem explicativa ao usuário, além de usar os operadores lógicos para entregar as respostas que o usuário pediu para o sistema.
                                case "1": 
                                    print("Divisão inteira =", numero_1 // numero_2)
                                    time.sleep(2)
                                    continue
                                case "2":
                                    print("Resto da divisão =", numero_1 % numero_2)
                                    time.sleep(2)
                                    continue
                                case "3":
                                    a = numero_1
                                    b = numero_2

                                    while b != 0:
                                        a, b = b, a % b#Dentro deste loop o A vai receber o valor de B e o B vai receber o valor do resto da divisão de A por B. Com isso o loop se estende até que B seja zero, obedecendo então à matemática de Euclides. 

                                    print("MDC =", a)
                                    time.sleep(2)
                                    continue
                                case "4":#Aqui vamos descrever as respostas através do algoritmo de Euclides. 
                                    a = numero_1
                                    b = numero_2

                                    while b != 0:#A Operação abaixo só vai acontecer se b não for zero. 
                                        a, b = b, a % b#Certo aqui verificamos que A vai acabar recebendo o valor de B e B vai acabar recebendo o resto da divisão entre A e B. 

                                    mdc = a
                                    mmc = (numero_1 * numero_2) // mdc#Aqui foi usado justamente a metodologia que ele usa pra descrever o MMC. 

                                    print("MMC =", mmc)
                                    time.sleep(2)
                                    continue
                                case "0":
                                    print("\nPrograma encerrado.")
                                    sys.exit()
                                case "V":
                                    voltar_menu_principal = True
                                    break
                                case _:
                                    print("Operação inválida.")
                                    time.sleep(2)
                                    continue
                        if voltar_menu_principal:
                            break
                    case "N":
                        print("\nReiniciando coleta...\n")
                        continue
                    case "0":
                        print("\nPrograma encerrado.")
                        sys.exit()
                    case "V":
                        break
                    case _:
                        print("\nOpção inválida.\n")
        case "3":
                    print(f"{nome} você optou pela 3")
                    print("Agora vamos trabalhar em Z_n.")
                    print("A função 0 foi desativada por enquanto.")
                    while True:
                        voltar_menu_principal = False #Bem essa variável vai ser presente em todos os loops para que a função voltar consiga desempenhar sua função. Como disse antes. 
                        n = int(input(f"Solicito que me passe o valor de n por favor {nome}: "))
                        print(f"\nValor de n = {n}")
                        resposta = input("\nEstá correto?\n(S = Sim, N = Não, 0 = Sair, V = Voltar): ").upper()
                        match resposta:
                            case "S":
                                while True:
                                    print("\nEscolha uma operação:\n1 - Tabela da adição modular em Z_n\n2 - Tabela da multiplicação modular em Z_n\n3 - Verificar se a ≡ b (mod n)\n0 - Encerrar programa\nV - Voltar")
                                    operacao = input("Digite a opção: ").upper()
                                    match operacao:#Bem aqui novamente, dentro de cada print, eu vou apresentar uma mensagem explicativa ao usuário, além de usar os operadores lógicos para entregar as respostas que o usuário pediu para o sistema.
                                        case "1":
                                            print("\nTabela da adição modular em Z_n:\n")
                                            for i in range(n):#Aqui eu vou usar um tipo diferente de loop, o for. Com ele eu vou criar a tabela porque nessa primeira linha eu estou dizendo pro i que vai ser a linha do meu sistema variar a trn. 
                                                for j in range(n):#Porém para o i poder variar, antes ele vai ter que fazer toda a variação de j até n. 
                                                    print((i + j) % n, end="\t")#E aqui ele vai estar pintando justamente a formação da tabela. Como se dá a tabela? Fazendo o i + j. Depois Coletando o resto pela divisão do n que o usuário colocou e esse end\T significa que, quando ele terminar essa primeira operação do print, ele vai dar um espaço na horizontal. 
                                                print("\n")#Esse print  é basicamente uma quebra de linha para que o usuário saiba que toda vez que o i for variar ele vai ter que pular desse jeito, corrigindo a tabela Deixando-a coerentes . 
                                            time.sleep(2)
                                            continue
                                        case "2":
                                            print("\nTabela da multiplicação modular em Z_n:\n")
                                            for i in range(n):#Nesse Outro for: eu vou usar a mesma teoria porém desta vez eu vou multiplicar os índices ao invés de somar. 
                                                for j in range(n):
                                                    print((i * j) % n, end="\t")
                                                print("\n")
                                            time.sleep(2)
                                            continue
                                        case "3":
                                            a = int(input("\nDigite o valor de a: "))
                                            b = int(input("Digite o valor de b: "))

                                            print(f"\na = {a}")
                                            print(f"b = {b}")
                                            time.sleep(2)
                                            if (a - b) % n == 0:
                                                print(f"\n{a} = {b} (mod {n})")
                                            else:
                                                print(f"\n{a} != {b} (mod {n})")
                                            time.sleep(2)
                                            continue
                                        case "0":
                                            print("\nPrograma encerrado.")
                                            sys.exit()
                                        case "V":
                                            voltar_menu_principal = True
                                            break
                                        case _:
                                            print("Operação inválida.")
                                            continue
                                if voltar_menu_principal:
                                    break
                            case "N":
                                print("\nReiniciando coleta...\n")
                                time.sleep(2)
                                continue
                            case "0":
                                print(f"Ate logo {nome}.")
                                sys.exit()
                            case "V":
                                break
                            case _:
                                print("\nOpção inválida.\n")
                                
        case "4":
            print(f"{nome} voce optou pela 4")
            print("Agora vamos verificar se um elemento  em Z_n.")
            print("A função 0 foi desativada por enquanto.")
            while True:
                voltar_menu_principal = False
                n = int(input("Digite o valor de n: "))
                x = int(input("Digite o valor de x: "))
                print(f"\nn = {n}")
                print(f"x = {x}")

                resposta = input("\nEstá correto?\n(S = Sim,N = Não,0 = Sair,V = Voltar): ").upper()

                match resposta:
                    case "S":
                        while True:
                            print("\nEscolha uma operação:\n1 - Verificar se x possui inverso multiplicativo módulo n\n2 - Mostrar o inverso multiplicativo\n0 - Encerrar programa\nV - Voltar")

                            operacao = input("Digite a opção: ").upper()

                            match operacao:
                                case "1":
                                    a = x
                                    b = n
                                    while b != 0:
                                        a, b = b, a % b

                                    if a == 1:
                                        print(f"{x} possui inverso multiplicativo módulo {n}.")
                                    else:
                                        print(f"{x} não possui inverso multiplicativo módulo {n}.")
                                    time.sleep(2)
                                    continue
                                case "2":
                                    a = x
                                    b = n
                                    t0 = 0
                                    t1 = 1

                                    while b != 0:#Aqui novamente eu vou usar um loop que eu já havia apresentado em cima. 
                                        q = a // b
                                        a, b = b, a % b
                                        t0, t1 = t1, t0 - q * t1#Nessa parte eu demonstro qual variável irá trocar de valor e a operação de onde veio esse valor. 

                                    if a == 1:# Aqui eu vou verificar o final do meu problema e então eu vou decidir de dois modos:
                                              #Caso ele possua, ele vai fazer essa parte do if.
                                              # Caso ele não possua, ele vai printar o else.
                                        inverso = t0 % n
                                        print(f"O inverso multiplicativo de {x} módulo {n} é {inverso}.")
                                    else:
                                        print(f"{x} não possui inverso multiplicativo módulo {n}.")

                                    time.sleep(2)
                                    continue
                                case "0":
                                    print(f"\nPrograma encerrado.\nAté logo {nome}.")
                                    sys.exit()
                                case "V":
                                    voltar_menu_principal = True
                                    break
                                case _:
                                    print("Operação inválida.")
                                    time.sleep(2)
                                    continue
                        if voltar_menu_principal:
                            break
                    case "N":
                        print("\nReiniciando coleta...\n")
                        continue
                    case "0":
                        print(f"\nPrograma encerrado.\nAté logo {nome}.")
                        sys.exit()

                    case "V":
                        break
                    case _:
                        print("\nOpção inválida.\n")
                        continue
                 
        case "0":
            print(f"Ate logo {nome}.")
            sys.exit()#deixei a função zero caso ele queira, em qualquer momento, desligar o sistema.
        case _:
            print(f"Opção inválida!\n{nome}digite \n 1,2,3para seguir\n 0 parar ")