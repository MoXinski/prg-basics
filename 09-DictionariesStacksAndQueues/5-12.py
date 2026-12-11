import queue
rev = queue.LifoQueue()
word = input('Enter a word to reverse: ')
for letter in word:
    rev.put(letter)
a=''
while True:
    if not rev.empty():
        a+=rev.get()
    else:
        break
print(a)