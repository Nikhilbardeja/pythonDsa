a, b = 0, 1
print(0, end=" ")
while (a < 100):
    print(b, end=" ")

    temp = a
    a = b
    b = temp + b


0, 1,   1, 2,    3, 5