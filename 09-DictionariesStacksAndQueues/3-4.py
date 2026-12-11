import queue
n = int(input('Enter any natural number:'))
print(f'Natural number: {n}')
bin = queue.LifoQueue()

while n>0:
    x=n%2
    bin.put(x)
    n=n//2
binary = ''
while True:
    if bin.empty():
        break
    binary += str(bin.get())

print(f'Binary number: {binary}')
