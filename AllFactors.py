import math

def all_factors(n):
    for i in range(1,round(math.sqrt(n))+1,1):
        if(n%i==0):
            if(i!=n%i):
                print(i,' x ',n/i)

print(round(math.sqrt(30)))
all_factors(30)