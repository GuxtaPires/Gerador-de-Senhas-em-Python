
import secrets
import string

print("================================")
print("       GERADOR DE SENHAS")
print("================================")

# Solicitando o tamanho da senha
try:
    tamanho = int(input("\nQuantos caracteres sua senha deve ter? "))

    # Validando o tamanho
    if tamanho < 1 or tamanho > 128:
        print("\nErro: escolha um tamanho entre 1 e 128.")

    else:
        # Perguntando quais caracteres utilizar
        usar_minusculas = input(
            "Incluir letras minúsculas? (s/n): "
        ).lower()

        usar_maiusculas = input(
            "Incluir letras maiúsculas? (s/n): "
        ).lower()

        usar_numeros = input(
            "Incluir números? (s/n): "
        ).lower()

        usar_simbolos = input(
            "Incluir símbolos? (s/n): "
        ).lower()

        # Criando o conjunto de caracteres
        caracteres = ""

        # Criando a lista de categorias
        categorias = []

        if usar_minusculas == "s":
            caracteres += string.ascii_lowercase
            categorias.append(string.ascii_lowercase)

        if usar_maiusculas == "s":
            caracteres += string.ascii_uppercase
            categorias.append(string.ascii_uppercase)

        if usar_numeros == "s":
            caracteres += string.digits
            categorias.append(string.digits)

        if usar_simbolos == "s":
            caracteres += string.punctuation
            categorias.append(string.punctuation)

        # Verificando se alguma categoria foi selecionada
        if caracteres == "":
            print("\nErro: selecione pelo menos uma categoria!")

        # Verificando se o tamanho comporta as categorias
        elif tamanho < len(categorias):
            print(
                "\nErro: tamanho insuficiente para "
                "as categorias escolhidas!"
            )

        else:
            # Criando a lista da senha
            senha = []

            # Garantindo um caractere de cada categoria
            for categoria in categorias:
                senha.append(secrets.choice(categoria))

            # Completando o tamanho da senha
            while len(senha) < tamanho:
                senha.append(secrets.choice(caracteres))

            # Embaralhando os caracteres
            secrets.SystemRandom().shuffle(senha)

            # Convertendo a lista em uma string
            senha = "".join(senha)

            # Exibindo a senha
            print(f"\nSua senha gerada foi: {senha}")

except ValueError:
    print("\nErro: você precisa digitar um número inteiro!")
