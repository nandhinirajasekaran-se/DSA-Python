import math
def pow(x,n):
    if(n<1):
        return 1
    temp = pow(x,math.floor(n/2))
    if(n%2==0):
       return temp*temp
    else:
        return temp*temp*x

print(pow(1,5))