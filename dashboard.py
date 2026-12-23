"""Gera um dashboard visual (HTML) da conferência de pedidos x notas.

Uso:  python dashboard.py
Abre o resultado no navegador: saida/dashboard.html
Sem instalar nada — só biblioteca padrão do Python.
"""
import csv
import os
import webbrowser
from collections import Counter, defaultdict

from conferencia import carregar_csv, conferir

ROTULOS = {
    "valor_diferente": "Valor diferente",
    "pedido_sem_nota": "Pedido sem nota",
    "nota_sem_pedido": "Nota sem pedido",
    "nota_duplicada": "Nota duplicada",
}
CORES = {
    "valor_diferente": "#f59e0b",
    "pedido_sem_nota": "#ef4444",
    "nota_sem_pedido": "#8b5cf6",
    "nota_duplicada": "#06b6d4",
}


def reais(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def barras(contagem):
    maior = max(contagem.values()) if contagem else 1
    linhas = []
    for tipo, total in contagem.most_common():
        largura = round(total / maior * 100)
        linhas.append(f"""
        <div class="barra-linha">
          <span class="barra-rotulo">{ROTULOS.get(tipo, tipo)}</span>
          <div class="barra-trilho"><div class="barra" style="width:{largura}%;background:{CORES.get(tipo, '#64748b')}"></div></div>
          <strong>{total}</strong>
        </div>""")
    return "".join(linhas)


def gerar_dashboard():
    pedidos = carregar_csv("dados/pedidos.csv")
    notas = carregar_csv("dados/notas.csv")
    divergencias = conferir(pedidos, notas)

    faturados = [p for p in pedidos if p["status"] == "faturado"]
    total_faturado = sum(float(p["valor"]) for p in faturados)
    por_tipo = Counter(d["tipo"] for d in divergencias)
    por_status = Counter(p["status"] for p in pedidos)
    pedidos_ok = len(faturados) - sum(
        1 for d in divergencias if d["tipo"] in ("pedido_sem_nota", "valor_diferente"))
    taxa_ok = round(pedidos_ok / len(faturados) * 100) if faturados else 0

    por_cliente = defaultdict(float)
    for p in faturados:
        por_cliente[p["cliente"]] += float(p["valor"])
    top_clientes = sorted(por_cliente.items(), key=lambda item: -item[1])[:5]
    maior_cliente = top_clientes[0][1] if top_clientes else 1
    clientes_html = "".join(f"""
        <div class="barra-linha">
          <span class="barra-rotulo">{cliente}</span>
          <div class="barra-trilho"><div class="barra" style="width:{round(valor / maior_cliente * 100)}%;background:#22c55e"></div></div>
          <strong>{reais(valor)}</strong>
        </div>""" for cliente, valor in top_clientes)

    linhas_tabela = "".join(f"""
        <tr>
          <td><span class="selo" style="background:{CORES.get(d['tipo'], '#64748b')}22;color:{CORES.get(d['tipo'], '#64748b')}">{ROTULOS.get(d['tipo'], d['tipo'])}</span></td>
          <td>{d['pedido'] or '—'}</td>
          <td>{d['detalhe']}</td>
        </tr>""" for d in divergencias)

    html = f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Dashboard — Conferência de Pedidos x Notas</title>
<style>
  * {{ box-sizing: border-box; margin: 0; font-family: 'Segoe UI', Arial, sans-serif; }}
  body {{ background: #0f172a; color: #e2e8f0; padding: 32px; }}
  h1 {{ font-size: 26px; }} .sub {{ color: #94a3b8; margin: 6px 0 24px; }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 16px; margin-bottom: 16px; }}
  .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 14px; padding: 18px; }}
  .card .rotulo {{ color: #94a3b8; font-size: 13px; text-transform: uppercase; letter-spacing: .05em; }}
  .card .numero {{ font-size: 32px; font-weight: 700; margin-top: 6px; }}
  .card .detalhe {{ color: #94a3b8; font-size: 13px; margin-top: 4px; }}
  .vermelho {{ color: #f87171; }} .verde {{ color: #4ade80; }} .azul {{ color: #38bdf8; }} .amarelo {{ color: #fbbf24; }}
  .grade {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 16px; margin-bottom: 16px; }}
  .painel {{ background: #1e293b; border: 1px solid #334155; border-radius: 14px; padding: 20px; }}
  .painel h2 {{ font-size: 16px; margin-bottom: 16px; }}
  .barra-linha {{ display: flex; align-items: center; gap: 12px; margin-bottom: 12px; font-size: 14px; }}
  .barra-rotulo {{ width: 170px; color: #cbd5e1; }}
  .barra-trilho {{ flex: 1; background: #0f172a; border-radius: 99px; height: 14px; overflow: hidden; }}
  .barra {{ height: 100%; border-radius: 99px; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
  th {{ text-align: left; color: #94a3b8; padding: 10px; border-bottom: 1px solid #334155; }}
  td {{ padding: 10px; border-bottom: 1px solid #1e293b; color: #cbd5e1; }}
  .selo {{ padding: 3px 10px; border-radius: 99px; font-size: 12px; font-weight: 600; white-space: nowrap; }}
  .rodape {{ color: #64748b; font-size: 12px; margin-top: 20px; }}
</style></head><body>
  <h1>📦 Conferência de Pedidos x Notas</h1>
  <p class="sub">Automação em Python que detecta divergências entre pedidos e faturamento · dados fictícios</p>

  <div class="cards">
    <div class="card"><div class="rotulo">Pedidos conferidos</div><div class="numero azul">{len(pedidos)}</div><div class="detalhe">{por_status.get('faturado', 0)} faturados · {por_status.get('separacao', 0)} em separação</div></div>
    <div class="card"><div class="rotulo">Notas conferidas</div><div class="numero">{len(notas)}</div><div class="detalhe">documentos de faturamento</div></div>
    <div class="card"><div class="rotulo">Divergências</div><div class="numero vermelho">{len(divergencias)}</div><div class="detalhe">precisam de ação da operação</div></div>
    <div class="card"><div class="rotulo">Pedidos OK</div><div class="numero verde">{taxa_ok}%</div><div class="detalhe">{pedidos_ok} de {len(faturados)} faturados sem erro</div></div>
    <div class="card"><div class="rotulo">Total faturado</div><div class="numero amarelo">{reais(total_faturado)}</div><div class="detalhe">soma dos pedidos faturados</div></div>
  </div>

  <div class="grade">
    <div class="painel"><h2>⚠️ Divergências por tipo</h2>{barras(por_tipo)}</div>
    <div class="painel"><h2>🏆 Faturamento por cliente (top 5)</h2>{clientes_html}</div>
  </div>

  <div class="painel">
    <h2>🔎 Detalhe das divergências</h2>
    <table><tr><th>Tipo</th><th>Pedido</th><th>Detalhe</th></tr>{linhas_tabela}</table>
  </div>

  <p class="rodape">Gerado automaticamente por dashboard.py · projeto pessoal de estudo, dados fictícios · github.com/Rooghh/conferencia-pedidos-notas</p>
</body></html>"""

    os.makedirs("saida", exist_ok=True)
    caminho = os.path.abspath("saida/dashboard.html")
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(html)
    print(f"Dashboard gerado: {caminho}")
    webbrowser.open(f"file://{caminho}")
    return caminho


if __name__ == "__main__":
    gerar_dashboard()
