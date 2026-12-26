num = 12345

def reverseNum(num):
    result = 0

    while (num != 0):
        digit = num%10
        num = int(num/10)

        result = result*10 + digit
    return result
    

if __name__ == "__main__":
    print(reverseNum(num))