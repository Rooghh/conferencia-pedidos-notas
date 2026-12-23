"""Gera dados FICTÍCIOS de pedidos e notas para o projeto de conferência.

Nenhum dado real de empresa é usado. As divergências são plantadas de
propósito para a conferência ter o que encontrar.
"""
import csv
import os
import random

random.seed(42)  # mesma "bagunça" toda vez que rodar

CLIENTES = ["Mercado Alfa", "Papelaria Beta", "Loja Gama", "Distribuidora Delta",
            "Atacado Ômega", "Comercial Sigma", "Varejo Tau", "Empório Zeta"]
PRODUTOS = ["Caixa de papel A4", "Toner preto", "Etiqueta térmica rolo",
            "Caneta azul cx50", "Pasta suspensa", "Fita adesiva", "Grampeador"]


def gerar():
    os.makedirs("dados", exist_ok=True)
    pedidos = []
    for numero in range(1, 101):  # 100 pedidos fictícios
        pedidos.append({
            "pedido": numero,
            "cliente": random.choice(CLIENTES),
            "produto": random.choice(PRODUTOS),
            "quantidade": random.randint(1, 50),
            "valor": round(random.uniform(80, 4000), 2),
            "status": random.choice(["faturado", "faturado", "faturado", "separacao"]),
        })

    notas = []
    for pedido in pedidos:
        if pedido["status"] != "faturado":
            continue  # pedido em separação ainda não tem nota: normal
        if pedido["pedido"] % 17 == 0:
            continue  # DIVERGÊNCIA plantada: faturado sem nota
        valor = pedido["valor"]
        if pedido["pedido"] % 13 == 0:
            valor = round(valor * 1.1, 2)  # DIVERGÊNCIA plantada: valor diferente
        notas.append({"nota": 5000 + pedido["pedido"], "pedido": pedido["pedido"],
                      "valor": valor})

    # DIVERGÊNCIA plantada: nota sem pedido + nota duplicada
    notas.append({"nota": 9999, "pedido": 777, "valor": 1234.56})
    if notas:
        notas.append(dict(notas[0]))

    with open("dados/pedidos.csv", "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=list(pedidos[0].keys()))
        escritor.writeheader()
        escritor.writerows(pedidos)

    with open("dados/notas.csv", "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=list(notas[0].keys()))
        escritor.writeheader()
        escritor.writerows(notas)

    print(f"Gerados {len(pedidos)} pedidos e {len(notas)} notas fictícios em dados/")


if __name__ == "__main__":
    gerar()
