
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
# FUNÇÃO: Solicitar tamanho da senha
# ==========================================

def solicitar_tamanho():
    while True:
        try:
            tamanho = int(input("Quantos caracteres deseja? "))

            if 1 <= tamanho <= 128:
                return tamanho

            print("Digite um tamanho entre 1 e 128.")

        except ValueError:
            print("Erro: digite um número inteiro!")


# ==========================================
# FUNÇÃO: Solicitar quantidade de senhas
# ==========================================

def solicitar_quantidade():
    while True:
        try:
            quantidade = int(
                input("Quantas senhas deseja gerar? ")
            )

            if 1 <= quantidade <= 100:
                return quantidade

            print("Escolha uma quantidade entre 1 e 100.")

        except ValueError:
            print("Erro: digite um número inteiro!")


# ==========================================
# FUNÇÃO: Selecionar categorias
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
# FUNÇÃO: Gerar uma senha
# ==========================================

def gerar_senha(tamanho, categorias):
    caracteres = "".join(categorias)

    senha = []

    # Garantindo um caractere de cada categoria
    for categoria in categorias:
        senha.append(secrets.choice(categoria))

    # Completando o tamanho solicitado
    while len(senha) < tamanho:
        senha.append(secrets.choice(caracteres))

    # Embaralhando os caracteres
    secrets.SystemRandom().shuffle(senha)

    # Convertendo a lista em string
    return "".join(senha)


# ==========================================
# FUNÇÃO: Gerar várias senhas
# ==========================================

def gerar_varias_senhas(tamanho, categorias, quantidade):
    senhas = []

    for i in range(quantidade):
        senha = gerar_senha(tamanho, categorias)

        senhas.append(senha)

    return senhas


# ==========================================
# FUNÇÃO PRINCIPAL: Menu
# ==========================================

def main():
    while True:
        print("\n================================")
        print("       GERADOR DE SENHAS")
        print("================================")
        print("1 - Gerar uma senha")
        print("2 - Gerar várias senhas")
        print("3 - Sobre o projeto")
        print("0 - Sair")
        print("================================")

        opcao = input("Escolha uma opção: ").strip()

        # Encerrar o programa
        if opcao == "0":
            print("\nEncerrando o programa...")
            break

        # Sobre o projeto
        elif opcao == "3":
            print("\nGerador de Senhas")
            print("Desenvolvido em Python.")
            print("Projeto de aprendizado de programação.")
            continue

        # Gerar uma ou várias senhas
        elif opcao == "1" or opcao == "2":

            tamanho = solicitar_tamanho()

            categorias = selecionar_caracteres()

            # Verificando categorias selecionadas
            if not categorias:
                print("Erro: selecione pelo menos uma categoria!")
                continue

            # Verificando tamanho mínimo
            if tamanho < len(categorias):
                print("Erro: tamanho insuficiente para as categorias!")
                continue

            # Gerar uma senha
            if opcao == "1":
                senha = gerar_senha(tamanho, categorias)

                print("\nSenha gerada:")
                print(senha)

            # Gerar várias senhas
            elif opcao == "2":
                quantidade = solicitar_quantidade()

                senhas = gerar_varias_senhas(
                    tamanho,
                    categorias,
                    quantidade
                )

                print("\nSenhas geradas:")

                for i, senha in enumerate(senhas, start=1):
                    print(f"{i}. {senha}")

        # Opção inválida
        else:
            print("\nOpção inválida! Escolha novamente.")


# ==========================================
# EXECUÇÃO DO PROGRAMA
# ==========================================

if __name__ == "__main__":
    main()
