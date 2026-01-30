import pandas as pd

dados = {
    "id": [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20],
    
    "produto": [
        "Arroz 5kg", "Feijão 1kg", "Macarrão Espaguete", "Açúcar 1kg",
        "Café 500g", "Leite Integral 1l", "Óleo de Soja", "Farinha de Trigo",
        "Margarina 500g", "Sal 1kg", "Biscoito Cream Cracker",
        "Achocolatado 400g", "Refrigerante 2l", "Água Mineral 20l",
        "Sabonete", "Detergente", "Papel Higiênico 12un",
        "Xampu", "Frango Congelado 1kg", "Queijo Mussarela"
    ],
    
    "Preço": [
        28.90, 8.50, 4.99, 4.20, 16.80, 4.70, 7.90, 6.30, 7.50, 2.40,
        5.60, 9.90, 8.99, 12.00, 2.80, 2.50, 18.90, 14.50, 13.80, 39.90
    ],
    
    "Quantidade": [
        3, 5, 10, 6, 4, 12, 5, 4, 3, 8,
        6, 2, 7, 3, 15, 10, 2, 3, 5, 1
    ],
    
    "Data": [
        "2026-01-05", "2026-01-05", "2026-01-06", "2026-01-06",
        "2026-01-07", "2026-01-07", "2026-01-08", "2026-01-08",
        "2026-01-09", "2026-01-09", "2026-01-10", "2026-01-10",
        "2026-01-11", "2026-01-11", "2026-01-12", "2026-01-12",
        "2026-01-13", "2026-01-13", "2026-01-14", "2026-01-14"
    ]
}

tabela = pd.DataFrame(dados)

tabela["Total de venda"] = tabela["Preço"]*tabela["Quantidade"]

# print(f"Total de faturamento: {tabela["Total de venda"].sum():.2f}")

# print(f"Média de vendas: {tabela["Total de venda"].mean():.2f}")

# print(f"Maior venda: {tabela["Total de venda"].max():.2f}")

# print(f"Menor venda: {tabela["Total de venda"].min():.2f}")

# tabela["Porcentagem de venda"] = tabela["Total de venda"]/tabela["Total de venda"].sum()*100

# print("Porcentagem de venda:")
# for i in range(len(tabela)):
#     print(f"{i+1}º venda: {tabela['Porcentagem de venda'][i]:.2f}%")

print(tabela[tabela['Quantidade']>2])

print(tabela[tabela['Quantidade']<2])