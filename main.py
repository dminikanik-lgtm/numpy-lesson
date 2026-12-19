import numpy as np

a = np.loadtxt('temps_10days.txt', comments='#')
print(a.shape)
print('Средняя:', a.mean())
print('Минимум:',a.min())
print('Максимум:', a.max())

print('Выше 25:', (a>25).sum())
print('Ниже 18:', (a < 18).sum())

d = a.reshape(10,24)
print('Средние по дням:', d.mean(axis=1))

k = a.argmax()
print('Самый жаркий час (день, час, температура):', k//24+1, k%24, a[k])

h = d.argmax(axis=1)
print('Максимумы по дням:')
for i in range(10):
    print(i+1, h[i], d[i,h[i]])

b = a[np.abs(a-a.mean()) > 3*a.std()]
print('Аномалий:',len(b))
print(b)
