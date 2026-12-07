import queue
n = int(input('Enter any natural number:'))
print(f'Natural number: {n}')
while n==1 or n==0:
    bin = queue.LifoQueue()
    bin.put(n%2)
    n=n/2
while not bin.empty():
    binary = bin.get()
    print(f'Binary number: {binary}')
