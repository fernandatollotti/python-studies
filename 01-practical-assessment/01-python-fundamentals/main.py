sales = [
    {"product": "Notebook", "price": 3500},
    {"product": "Mouse", "price": 80},
    {"product": "Keyboard", "price": 150},
    {"product": "Monitor", "price": 1200},
    {"product": "Mouse", "price": 80}
]

total = 0
largest_sale = max(sales, key=lambda item: item['price'])
total_itens = len(sales)

for sale in sales:
    total += int(sale.get('price'))

ticket = total / total_itens



print(f'Total de vendas: R$ {total:.2f}')
print(f'Ticket médio: R$ {ticket:.2f}')
print(f'O produto de maior preço: {largest_sale['product']}')
print(f'Quantidade de vendas: {total_itens}')
