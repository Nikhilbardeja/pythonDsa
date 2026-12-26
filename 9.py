num = 124
i  = 0
while (num != 0):
    digit = num%10
    num = int(num/10)

    i += 1

print(i)