import requests
import matplotlib.pyplot as plt
from collections import Counter

USUARIO = "anaclecia-eng-dev"

url = f"https://api.github.com/users/{USUARIO}/repos"

resposta = requests.get(
    url,
    params={"per_page": 100, "sort": "updated"},
    timeout=15
)

if resposta.status_code == 200:

    repositorios = resposta.json()

    linguagens = []

    for repo in repositorios:
        linguagem = repo["language"]

        if linguagem:
            linguagens.append(linguagem)

    quantidade = Counter(linguagens)

    print("=== PROJETOS POR LINGUAGEM ===")

    if quantidade:
        for linguagem, total in quantidade.items():
            print(f"{linguagem}: {total}")

        plt.figure(figsize=(9, 5))

        plt.bar(
            quantidade.keys(),
            quantidade.values()
        )

        plt.title("Projetos por Linguagem")
        plt.xlabel("Linguagens")
        plt.ylabel("Quantidade de projetos")

        plt.suptitle(
            "ANA CLÉCIA | ENGINEERING · DATA · DEVELOPMENT",
            fontsize=11
        )

        plt.tight_layout()
        plt.savefig("assets/projetos_por_linguagem.png", dpi=150)
        plt.show()

    else:
        print("Ainda não existem linguagens identificadas nos projetos.")
        print("Quando publicarmos projetos com código, o gráfico será preenchido.")

else:
    print("Erro ao consultar o GitHub:", resposta.status_code)