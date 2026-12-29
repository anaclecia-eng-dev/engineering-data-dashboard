import requests

USUARIO = "anaclecia-eng-dev"

url = f"https://api.github.com/users/{USUARIO}/repos"

resposta = requests.get(
    url,
    params={"per_page": 100, "sort": "updated"},
    timeout=15
)

if resposta.status_code == 200:
    repositorios = resposta.json()

    linguagens = {}

    print("\n===== MEUS PROJETOS NO GITHUB =====\n")

    for repo in repositorios:
        nome = repo["name"]
        linguagem = repo["language"] or "Não informada"

        print(f"Projeto: {nome}")
        print(f"Linguagem: {linguagem}")
        print("-" * 35)

        linguagens[linguagem] = linguagens.get(linguagem, 0) + 1

    print("\n===== RESUMO POR LINGUAGEM =====")

    for linguagem, quantidade in linguagens.items():
        print(f"{linguagem}: {quantidade} projeto(s)")

else:
    print("Erro ao consultar o GitHub:", resposta.status_code)