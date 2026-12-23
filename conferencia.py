"""Conferência automática de pedidos x notas (dados fictícios).

Lê os CSVs, encontra divergências e gera um relatório.
Projeto pessoal de estudo — inspirado em rotinas de logística/faturamento.
"""
import csv
import os
from collections import Counter


def carregar_csv(caminho):
    """Lê um CSV e devolve uma lista de dicionários (uma linha = um dict)."""
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))


def detectar_duplicados(registros, chave):
    """Devolve os valores de `chave` que aparecem mais de uma vez."""
    contagem = Counter(registro[chave] for registro in registros)
    return [valor for valor, total in contagem.items() if total > 1]


def conferir(pedidos, notas):
    """Compara pedidos e notas e devolve a lista de divergências."""
    divergencias = []

    # Índice: número do pedido -> nota (dicionário pra buscar rápido)
    nota_por_pedido = {}
    for nota in notas:
        nota_por_pedido.setdefault(nota["pedido"], nota)

    pedidos_conhecidos = set()
    for pedido in pedidos:
        numero = pedido["pedido"]
        pedidos_conhecidos.add(numero)
        nota = nota_por_pedido.get(numero)

        if pedido["status"] == "faturado" and nota is None:
            divergencias.append({"tipo": "pedido_sem_nota", "pedido": numero,
                                 "detalhe": "pedido faturado sem nota correspondente"})
        elif nota is not None and float(nota["valor"]) != float(pedido["valor"]):
            divergencias.append({"tipo": "valor_diferente", "pedido": numero,
                                 "detalhe": f"pedido R$ {pedido['valor']} x nota R$ {nota['valor']}"})

    for nota in notas:
        if nota["pedido"] not in pedidos_conhecidos:
            divergencias.append({"tipo": "nota_sem_pedido", "pedido": nota["pedido"],
                                 "detalhe": f"nota {nota['nota']} sem pedido correspondente"})

    for duplicado in detectar_duplicados(notas, "nota"):
        divergencias.append({"tipo": "nota_duplicada", "pedido": "",
                             "detalhe": f"nota {duplicado} aparece mais de uma vez"})

    return divergencias


def gerar_relatorio(divergencias, caminho="saida/divergencias.csv"):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["tipo", "pedido", "detalhe"])
        escritor.writeheader()
        escritor.writerows(divergencias)
    return caminho


def main():
    pedidos = carregar_csv("dados/pedidos.csv")
    notas = carregar_csv("dados/notas.csv")
    divergencias = conferir(pedidos, notas)
    caminho = gerar_relatorio(divergencias)

    resumo = Counter(d["tipo"] for d in divergencias)
    print(f"Conferidos {len(pedidos)} pedidos x {len(notas)} notas")
    print(f"Divergências encontradas: {len(divergencias)}")
    for tipo, total in sorted(resumo.items()):
        print(f"  - {tipo}: {total}")
    print(f"Relatório salvo em {caminho}")


if __name__ == "__main__":
    main()
