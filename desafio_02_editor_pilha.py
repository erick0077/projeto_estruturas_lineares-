# Desafio 2: Editor de texto com opção de desfazer
# Estrutura utilizada: pilha (lista) com append() e pop()
# Comportamento LIFO: Last In, First Out

pilha = []

while True:
    print()
    print("=== EDITOR DE TEXTO ===")
    print("[1] - Digitar palavra")
    print("[2] - Desfazer última palavra")
    print("[3] - Mostrar texto")
    print("[4] - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        palavra = input("Digite uma palavra: ").strip()
        if palavra != "":
            pilha.append(palavra)
            print(f"Palavra adicionada: {palavra}")
        else:
            print("Palavra vazia. Nenhuma palavra adicionada.")

    elif opcao == "2":
        if len(pilha) > 0:
            removida = pilha.pop()
            print(f"Palavra removida: {removida}")
        else:
            print("Nenhuma palavra para desfazer. A pilha está vazia.")

    elif opcao == "3":
        if len(pilha) > 0:
            texto_atual = " ".join(pilha)
            print(f"Texto atual: {texto_atual}")
        else:
            print("O texto está vazio.")

    elif opcao == "4":
        print("Saindo do editor...")
        break

    else:
        print("Opção inválida. Tente novamente.")
