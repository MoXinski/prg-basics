price_list = {
   'T-shirt': 19.99,
   'Jeans': 49.99,
   'Jacket': 89.99,
   'Sneakers': 59.99,
   'Hat': 15.99
}
count = 0
for product, price in price_list.items():
    print(f'{product} is {price}')
    count += price
print(count)
count_after_d = 0
for item, value in price_list.items():
    value = round(value*0.9, 2)
    price_list[item]=value
for product, price in price_list.items():
    print(f'After discount {product} is {price}')
    count_after_d += price
print(count_after_d)
