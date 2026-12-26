num = 12345
result = 0

while (num != 0):
    digit = num%10
    num = int(num/10)

    result = result*10 + digit

    print(result)

print(result)