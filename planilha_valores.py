import pandas as pd

df = pd.read_excel("PRIME - APROVADAS SEM MOVIMENTAÇÃO 22-04-2026.xlsx")

df['total'] = df['Valor Total de Itens'] + df['Valor Total de MDO']

def formatar_valor(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

total       = df['total'].sum()
media       = df['total'].mean()
maior       = df['total'].max()
soma_itens  = df['Valor Total de Itens'].sum()

relatorio = f"""📊 Relatório de Vendas

Total (Itens + MDO): {formatar_valor(total)}
Média por OS:        {formatar_valor(media)}
Maior valor:         {formatar_valor(maior)}
Soma só de Itens:    {formatar_valor(soma_itens)}
Soma só de MDO:      {formatar_valor(total - soma_itens)}
"""

with open("relatorio.txt", "w", encoding="utf-8") as f:
    f.write(relatorio)

print(relatorio)
print("✅ Relatório gerado com sucesso!")