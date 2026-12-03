# Programa para realizar operações com três valores numéricos fornecidos pelo usuário


# Utiliza um menu interativo para escolher a operação desejada

def obter_valores():
    """Solicita ao usuário três valores numéricos e os retorna como uma lista."""
    return [int(input(f"Digite o {i+1}º valor: ")) for i in range(3)]

def somar_pares(valores):
    """Soma e retorna apenas os valores pares da lista fornecida."""
    return sum(valor for valor in valores if valor % 2 == 0)

def multiplicar(valores):
    """Multiplica todos os valores da lista e retorna o resultado."""
    resultado = 1
    for valor in valores:
        resultado *= valor
    return resultado

def maior_valor(valores):
    """Retorna o maior valor presente na lista."""
    return max(valores)

def exibir_menu():
    """Exibe o menu de opções para o usuário."""
    print("\nMENU")
    print("(1) Somar os valores pares")
    print("(2) Multiplicar os valores")
    print("(3) Mostrar maior valor")
    print("(4) Inserir novos valores")
    print("(0) Sair do programa")

def menu():
    """Gerencia o fluxo do programa permitindo ao usuário escolher opções do menu."""
    valores = obter_valores()  # Solicita os valores iniciais
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            print("Soma dos valores pares:", somar_pares(valores))
        elif opcao == '2':
            print("Multiplicação dos valores:", multiplicar(valores))
        elif opcao == '3':
            print("Maior valor:", maior_valor(valores))
        elif opcao == '4':
            valores = obter_valores()  # Permite inserir novos valores
        elif opcao == '0':
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida! Tente novamente.")

# Executa o programa
menu()
