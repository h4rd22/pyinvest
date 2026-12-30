# PyInvest

Quanto R$ 1.000 mais R$ 500 por mês viram em dois anos? O PyInvest compara a resposta em quatro investimentos: CDB, LCI/LCA, poupança e fundo imobiliário. Ele roda no terminal e só usa a biblioteca padrão do Python.

```
Total investido: R$ 13.000,00
--------------------------------------------------
CDB        : R$ 14.322,98
Gráfico    : █████████████████████████████████████████████████
LCI/LCA    : R$ 14.370,80
Gráfico    : █████████████████████████████████████████████████
Poupança   : R$ 13.843,14
Gráfico    : ████████████████████████████████████████████████
```

Exemplo com CDI de 10,5% ao ano, CDB a 110% do CDI e LCI a 95%. A LCI ganha do CDB mesmo pagando menos, porque não tem imposto de renda.

## Como usar

```bash
python pyinvest.py            # pergunta os valores e mostra o relatório
python -m unittest -v         # roda os testes
```

Use ponto nos decimais: `10.5`, não `10,5`.

## As contas

| Investimento | Como é calculado |
|---|---|
| CDB | Percentual do CDI, com IR de 22,5% a 15% sobre o lucro, conforme o prazo |
| LCI/LCA | Percentual do CDI, sem IR |
| Poupança | 0,5% ao mês |
| FII | Cinco cenários com variação de até 3% para cima ou para baixo; mostra média, mediana e desvio padrão |

A taxa anual do CDI é convertida para mensal por juros compostos: `(1 + taxa) ** (1/12) - 1`.

## O que ele simplifica

- O IR do CDB usa o prazo total para todo o dinheiro. Na prática, cada aporte tem o próprio prazo e os últimos pagam mais.
- A poupança não inclui a TR.
- O mês tem sempre 30 dias.

É um exercício de programação, não uma recomendação de investimento.
