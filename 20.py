
def power(num, p):
    if ( p == 0):
        return 1

    return num*power(num, p-1)

print(power(3, 0))