import math

def primeFactors(a):
    if a <= 1:
        return
    else:
        for i in range(2, math.floor(math.sqrt(a))+1,1):
            while a % i == 0:
                print(i)
                a=a/i

print('The prime factors:')
primeFactors(121)