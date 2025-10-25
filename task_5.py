import math

print("Введите длину 1:")
x1 = int(input())

print("Введите длину 2:")
x2 = int(input())

print("Введите длину 3:")
x3 = int(input())

print("Введите длину 4:")
x4 = int(input())

p=(x1+ x2+x3+x4)/2
s=(x1 +x2)/math.fabs(x1-x2)*math.sqrt((p-x1)*(p-x2)*(p-x1-x3)*(p-x1-x4))
print(s)