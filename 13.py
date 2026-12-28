import math

def isPrime(num):

    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    
    i = 3

    while (i < math.isqrt(num)+1):
        if (num%i == 0): return False

        i += 2

    return True

num= 11

print(f"{num} is prime = {isPrime(num)}")