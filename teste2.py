# Programa de votação para eleição com múltiplos eleitores

def exibir_menu():
    """Exibe a lista de candidatos e as instruções de votação."""
    print("\n==== ELEIÇÃO ====")
    print("Digite o número do candidato para votar.")
    print("Digite 'SAIR' para encerrar a votação.")
    print("1 - Candidato A")
    print("2 - Candidato B")
    print("3 - Candidato C")

def votar(votos):
    """Registra os votos até que o usuário decida encerrar."""
    while True:
        exibir_menu()
        escolha = input("Seu voto: ").strip().upper()
        
        if escolha == "SAIR":
            break
        elif escolha in votos:
            votos[escolha] += 1
            print("Voto registrado com sucesso!")
        else:
            print("Opção inválida! Tente novamente.")

def exibir_resultados(votos):
    """Exibe os resultados da votação e o vencedor."""
    print("\n==== RESULTADOS DA ELEIÇÃO ====")
    for candidato, total_votos in votos.items():
        print(f"Candidato {candidato}: {total_votos} votos")
    
    if sum(votos.values()) == 0:
        print("\nNenhum voto foi registrado. A eleição foi cancelada.")
    else:
        vencedor = max(votos, key=votos.get)
        print(f"\nO vencedor da eleição é o Candidato {vencedor} com {votos[vencedor]} votos!")

def main():
    """Função principal que gerencia a votação."""
    votos = {"1": 0, "2": 0, "3": 0}
    votar(votos)
    exibir_resultados(votos)

# Executa o programa
main()
