with open('08-FileHandling/it_company.csv', 'r') as file:
    content = file.read()

i = 0
file_lines = content.splitlines()
for line in file_lines:
    if i%5==0 and i!=0:
        a = input('Press Enter key...')
        if a!='':
            break
    print(line)
    i+=1
