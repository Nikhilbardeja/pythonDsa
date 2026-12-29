
def armstrong(num):
    if num < 0:
        return False
    power = len(str(num))

    s = sum([int(dig)**power for dig in str(num)])

    return s == num


print(armstrong(153))