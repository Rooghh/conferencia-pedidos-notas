# Conferência Automática de Pedidos x Notas

Projeto pessoal de estudo, inspirado em rotinas de logística, SAC e faturamento.
**Todos os dados são fictícios** — nenhum dado, código ou processo interno de empresa.

## O problema
Numa operação de pedidos, divergências entre o que foi pedido e o que foi faturado
(pedido sem nota, nota sem pedido, valor diferente, duplicidade) costumam ser
descobertas tarde, na conferência manual de planilhas.

## O que este projeto faz
Um script em Python que:
1. Lê `dados/pedidos.csv` e `dados/notas.csv`
2. Confere pedido x nota e detecta divergências:
   - pedido sem nota
   - nota sem pedido
   - valor diferente entre pedido e nota
   - registro duplicado
3. Gera `saida/divergencias.csv` com o relatório e um resumo no terminal

## Como rodar
```bash
python gerar_dados.py   # cria os dados fictícios de exemplo
python conferencia.py   # confere e gera o relatório em CSV
python dashboard.py     # gera e abre o dashboard visual no navegador
```

## Dashboard
O `dashboard.py` transforma a conferência numa tela visual: cards com pedidos
conferidos, divergências, % de pedidos OK e total faturado, gráfico de
divergências por tipo, faturamento por cliente e a tabela detalhada dos erros.
Sem instalar nada — HTML gerado só com a biblioteca padrão do Python.

## Tecnologias
Python 3 (biblioteca padrão: `csv`, `collections`), listas, dicionários, funções e arquivos.

## O que eu aprendi / próximos passos
- [ ] Explicar cada função sem ler o código
- [ ] Adicionar conferência de estoque mínimo
- [ ] Evoluir para o mini-ERP de pedidos e estoque (SQLite)
- [ ] Dashboard com os indicadores da operação
