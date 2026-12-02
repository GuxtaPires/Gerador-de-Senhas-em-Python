<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=180&color=0:0d1117,55:35156b,100:813dd1&text=Password%20Generator&fontColor=ffffff&fontSize=42&fontAlignY=40&desc=Seguran%C3%A7a%20%7C%20Python%203%20%7C%20Secrets%20%7C%20CLI&descAlignY=62&descSize=16" width="100%" alt="Password Generator"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-813dd1?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Security-Password_Generation-813dd1?style=for-the-badge&logo=visualstudiocode&logoColor=white"/>
  <img src="https://img.shields.io/badge/Secrets-Criptografia_Segura-813dd1?style=for-the-badge&logo=github&logoColor=white"/>
</p>

<p align="center">
  <b>Aplicação de linha de comando desenvolvida em Python 3 para geração de senhas aleatórias criptograficamente seguras e personalizáveis.</b>
</p>

---

## 📌 Sobre o projeto

O **Password Generator** é uma aplicação desenvolvida em Python 3 com o objetivo de gerar senhas aleatórias e personalizáveis de maneira simples, rápida e segura.

A ferramenta permite ao usuário definir o comprimento desejado da senha (entre 1 e 128 caracteres) e escolher quais conjuntos de caracteres devem compor a combinação — incluindo letras maiúsculas, letras minúsculas, números e caracteres especiais — utilizando módulos nativos da linguagem voltados à segurança.

---

## 🎯 Objetivos

- Praticar fundamentos da linguagem Python, estruturas condicionais e manipulação de strings.
- Implementar validação rigorosa das entradas e opções fornecidas pelo usuário.
- Explorar módulos nativos do Python (`secrets` e `string`) para geração de valores aleatórios criptograficamente seguros.
- Desenvolver uma aplicação utilitária funcional via linha de comando (CLI).

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| **Python 3** | Linguagem principal para implementação da lógica, validações e fluxo da aplicação |
| **Módulo `secrets`** | Geração de valores aleatórios criptograficamente seguros para composição das senhas |
| **Módulo `string`** | Manipulação padronizada de conjuntos de caracteres (letras, dígitos e pontuação) |
| **Git & GitHub** | Controle de versão e documentação do repositório |

---

## 🏗️ Arquitetura e estrutura

A aplicação organiza o fluxo de configuração, validação e geração segura em uma estrutura enxuta:

- **Entrada e Validação:** Captura o tamanho desejado (1 a 128 caracteres) e as preferências de composição do usuário, verificando a consistência das escolhas antes de processar.
- **Montagem de Conjuntos (`string`):** Combina dinamicamente os alfabetos selecionados (maiúsculas, minúsculas, dígitos e símbolos especiais).
- **Geração Segura (`secrets`):** Seleciona aleatoriamente cada caractere da senha utilizando gerador criptográfico seguro e exibe o resultado final no console.

<pre>
Password_Generator/
├── main.py         # Código principal com validação de entradas e geração segura de senhas
└── README.md       # Documentação do repositório
</pre>

---

## ⚙️ Pré-requisitos

Para executar o projeto localmente, é necessário ter:

- **Python 3** instalado e configurado nas variáveis de ambiente.
- Terminal ou prompt de comando (ou IDE como **Visual Studio Code** ou **PyCharm**).
- Git instalado para clonar o repositório.

---

## 🚀 Como executar o projeto

### 1. Clone o repositório

<pre>
git clone https://github.com/GuxtaPires/Password_Generator.git
</pre>

### 2. Acesse a pasta do projeto

<pre>
cd Password_Generator
</pre>

### 3. Execute a aplicação

**Windows:**

<pre>
py main.py
</pre>

**Linux / macOS:**

<pre>
python3 main.py
</pre>

---

## 📚 Conhecimentos aplicados

O desenvolvimento deste projeto envolve conceitos essenciais de programação e segurança básica em Python:

- Geração de aleatoriedade criptograficamente segura com o módulo `secrets` (`secrets.choice`).
- Manipulação e concatenação de conjuntos de caracteres com o módulo `string` (`ascii_uppercase`, `ascii_lowercase`, `digits`, `punctuation`).
- Validação de entradas de usuário e tratamento de exceções (`try-except`) para garantir limites válidos (1 a 128 caracteres).
- Estruturas condicionais e de repetição para construção dinâmica da senha.

---

## 🔮 Possíveis evoluções

- Garantia obrigatória de inclusão de pelo menos um caractere de cada categoria selecionada pelo usuário.
- Cópia automática da senha gerada para a área de transferência (*clipboard*) utilizando `pyperclip`.
- Indicador visual de força da senha (fraca, média, forte ou muito forte) com base na entropia e comprimento.
- Criação de interface gráfica desktop (Tkinter / CustomTkinter) ou interface web com **Streamlit**.

---

## 👨‍💻 Desenvolvedor

**Gustavo Pires**

Estudante e profissional da área de tecnologia, com interesse em desenvolvimento de software, análise de dados, Business Intelligence e automação de processos.

<p align="left">
  <a href="https://github.com/GuxtaPires">
    <img src="https://img.shields.io/badge/GitHub-813dd1?style=for-the-badge&logo=github&logoColor=white"/>
  </a>
  <a href="https://www.linkedin.com/in/gustavodasilvapires">
    <img src="https://img.shields.io/badge/LinkedIn-813dd1?style=for-the-badge&logo=linkedin&logoColor=white"/>
  </a>
</p>

---

<p align="center">
  <i>Projeto desenvolvido para fins educacionais e de aprendizado em programação Python e geração segura de senhas.</i>
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=100&color=0:813dd1,55:35156b,100:0d1117&section=footer" width="100%" alt="Footer"/>
</p>
