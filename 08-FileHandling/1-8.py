with open('08-FileHandling/pets.txt', 'r') as file:
    content = file.read()

words = content.split()
count = 0
for word in words:
    count += 1
length = len(words)

print(f'Total number of words is {count} and the length of the list of words is {length}')