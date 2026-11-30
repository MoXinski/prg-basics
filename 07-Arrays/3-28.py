import math
import matplotlib.pyplot as plt

x = []
y = []
for degrees in range(0, 361):
    x.append(degrees)
    y.append(math.sin(math.radians(degrees)))

plt.plot(x, y)
plt.title('y = sin(x)')
plt.xlabel('degrees')
plt.show()
