###
# Reads from file, line by line
#
with open('08-FileHandling/countries.txt', 'r') as file:
    for line in file:
        print(line, end="")
