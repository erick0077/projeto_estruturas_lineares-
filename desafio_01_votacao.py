# Desafio 1: Sistema de votação de representantes
# Estrutura utilizada: lista + count() + condicionais

votos = []
candidatos_validos = ["ana", "bruno", "carlos"]

print("=== SISTEMA DE VOTAÇÃO ===")
print("Candidatos:")
print("1. Ana")
print("2. Bruno")
print("3. Carlos")
print()

while True:
    try:
        voto = input("Digite o nome do candidato (fim para encerrar): ").strip().lower()
    except EOFError:
        break

    if voto == "fim":
        break
    elif voto in candidatos_validos:
        votos.append(voto)
        print(f"Voto registrado para: {voto.capitalize()}")
    else:
        print("Voto inválido. Tente novamente.")
        try:
            input("Pressione Enter para continuar...")
        except EOFError:
            pass

    print()

# Contagem dos votos
votos_ana    = votos.count("ana")
votos_bruno  = votos.count("bruno")
votos_carlos = votos.count("carlos")

print()
print("=== RESULTADO DA VOTAÇÃO ===")
print(f"Ana: {votos_ana} votos")
print(f"Bruno: {votos_bruno} votos")
print(f"Carlos: {votos_carlos} votos")

# Determina o maior número de votos
maior = max(votos_ana, votos_bruno, votos_carlos)

# Verifica quais candidatos atingiram o maior número
vencedores = []
if votos_ana == maior:
    vencedores.append("Ana")
if votos_bruno == maior:
    vencedores.append("Bruno")
if votos_carlos == maior:
    vencedores.append("Carlos")

# Resultado final
if len(vencedores) > 1:
    print("Houve um empate entre os candidatos.")
else:
    print(f"O vencedor é: {vencedores[0]}")
