def f(sentence):
    count = 0
    for char in sentence:
        count += ord(char)
    if count % 3 == 0:
        return True
    else:
        return False

