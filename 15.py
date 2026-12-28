import math 

def countFactors(num):
    if num <= 0:
        return 0
    
    limit = math.sqrt(num) 
    count = 0

    for i in range(1, int(limit) + 1):
        if num % i == 0: # check complete devisions
            if i * i == num: # for perfect squares like 6 * 6 = 36, new factors is only 1 , that is 6
                count += 1
            else : # for normal 18 * 2 = 36 , new factors are 2 , that are 2 and 18
                count += 2

    return count


print(countFactors(36)) 
        