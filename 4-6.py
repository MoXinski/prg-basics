file_name = str(input('Enter a file name:'))
with open(file_name, 'r') as file:
    content = file.read()

#characters = content.count()
words = content.split().count()
lines = content.splitlines().count()

print(words, lines)