
import secrets
import string


# ==========================================
# FUNÇÃO: Perguntar sim ou não
# ==========================================

def perguntar_sim_nao(pergunta):
    while True:
        resposta = input(pergunta).lower().strip()

        if resposta == "s":
            return True

        elif resposta == "n":
            return False

        else:
            print("Resposta inválida! Digite s ou n.")


# ==========================================
# FUNÇÃO: Selecionar categorias de caracteres
# ==========================================

def selecionar_caracteres():
    categorias = []

    if perguntar_sim_nao("Incluir letras minúsculas? (s/n): "):
        categorias.append(string.ascii_lowercase)

    if perguntar_sim_nao("Incluir letras maiúsculas? (s/n): "):
        categorias.append(string.ascii_uppercase)

    if perguntar_sim_nao("Incluir números? (s/n): "):
        categorias.append(string.digits)

    if perguntar_sim_nao("Incluir símbolos? (s/n): "):
        categorias.append(string.punctuation)

    return categorias


# ==========================================
# FUNÇÃO: Gerar senha
# ==========================================

def gerar_senha(tamanho, categorias):
    caracteres = "".join(categorias)

    senha = []

    # Garantindo pelo menos um caractere
    # de cada categoria selecionada
    for categoria in categorias:
        senha.append(secrets.choice(categoria))

    # Completando o tamanho solicitado
    while len(senha) < tamanho:
        senha.append(secrets.choice(caracteres))

    # Embaralhando os caracteres
    secrets.SystemRandom().shuffle(senha)

    # Transformando a lista em string
    return "".join(senha)


# ==========================================
# FUNÇÃO PRINCIPAL
# ==========================================

def main():
    print("================================")
    print("       GERADOR DE SENHAS")
    print("================================")

    # Solicitando o tamanho
    try:
        tamanho = int(input("\nQuantos caracteres deseja? "))

    except ValueError:
        print("Erro: digite um número inteiro!")
        return

    # Validando tamanho
    if tamanho < 1 or tamanho > 128:
        print("Erro: escolha um tamanho entre 1 e 128.")
        return

    # Selecionando categorias
    categorias = selecionar_caracteres()

    # Validando categorias
    if not categorias:
        print("Erro: selecione pelo menos uma categoria!")
        return

    # Validando tamanho mínimo
    if tamanho < len(categorias):
        print("Erro: tamanho insuficiente para as categorias!")
        return

    # Gerando senha
    senha = gerar_senha(tamanho, categorias)

    # Exibindo resultado
    print("\n================================")
    print(f"Sua senha gerada foi: {senha}")
    print("================================")


# ==========================================
# EXECUÇÃO DO PROGRAMA
# ==========================================

if __name__ == "__main__":
    main()
