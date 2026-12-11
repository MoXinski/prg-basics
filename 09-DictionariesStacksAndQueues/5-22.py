import json
product = {}
# read product data from keyboard

product['name'] = str(input('Enter name of the product: '))
product['price'] = float(input('Enter price of the product: '))
product['paid'] = bool(input('Enter "True" if the product was paid for, else enter "False": '))

# save product data to json file
with open('product.json', 'w', encoding='UTF-8') as file:
    json.dump(product, file, indent=4)
