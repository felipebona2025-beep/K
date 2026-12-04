# =============================================================================
# Projeto 08 - Desafio "Serviço de escolha de nome para animais de estimação"
# O programa:
#   - sorteia nomes diferentes para machos e fêmeas
#   - pergunta quantos nomes o usuário precisa
#   - permite adicionar e remover nomes das listas
# =============================================================================

from random import choice           # choice(lista) -> sorteia 1 item da lista

# Duas listas separadas: uma para cada sexo do animal
nomes_machos = ["Martin", "Thor", "Bob", "Max", "Pipoca"]
nomes_femeas = ["Luna", "Mel", "Nina", "Amora", "Pandora"]


# -----------------------------------------------------------------------------
# FUNÇÃO escolher_lista(sexo)
# - Recebe 'm' ou 'f' e devolve a lista correspondente.
# - Como listas são passadas "por referência", alterar a lista devolvida
#   (append/remove) altera a lista original também.
# -----------------------------------------------------------------------------
def escolher_lista(sexo):
    if sexo == "m":
        return nomes_machos
    else:
        return nomes_femeas


print("Serviço de escolha de nome para animais de estimação")
print("------------------")
print('''
Menu
  n = sugerir nomes
  a = adicionar nome
  d = remover nome
  p = mostrar nomes
  q = sair
''')

executa = True
while executa:
    opcao = input("\n>_").strip().lower()

    if opcao == "n":
        sexo = input("Macho ou fêmea? (m/f): ").strip().lower()
        lista = escolher_lista(sexo)
        quantidade = int(input("Quantos nomes você precisa?: ").strip())

        if len(lista) == 0:
            print("Não há nomes nessa lista!")
        else:
            # Repete o sorteio "quantidade" vezes (um nome para cada animal)
            for i in range(quantidade):
                print("Você deve chamar seu animal de estimação de", choice(lista))

    elif opcao == "a":
        sexo = input("Lista de macho ou fêmea? (m/f): ").strip().lower()
        lista = escolher_lista(sexo)
        novo = input("Nome a adicionar: ").strip()
        if novo not in lista:       # evita nomes repetidos
            lista.append(novo)
        else:
            print("Esse nome já está na lista!")

    elif opcao == "d":
        sexo = input("Lista de macho ou fêmea? (m/f): ").strip().lower()
        lista = escolher_lista(sexo)
        remover = input("Nome a remover: ").strip()
        if remover in lista:        # só remove se existir (senão daria erro)
            lista.remove(remover)
        else:
            print("Esse nome não está na lista!")

    elif opcao == "p":
        print("Machos:", nomes_machos)
        print("Fêmeas:", nomes_femeas)

    elif opcao == "q":
        executa = False

    else:
        print("Escolha uma opção válida!")
