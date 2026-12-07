countries = [
{"name":"Poland", "population":38000000},
{'name': 'Germany', 'population': 83200000},
{'name': 'France', 'population': 67800000},
{'name': 'Russia', 'population': 160000000},
{'name': 'Czech Republic', 'population': 10000000}
]
print('COUNTRY', 'POPULATION')
for country in countries:
    print(f'{country['name']} {country['population']}')