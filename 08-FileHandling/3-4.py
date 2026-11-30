with open('08-FileHandling/it-company.csv') as file:
    content = file.read()

i = 0
for line in content:
    if i%5==0:
        print('Press Enter key...')
