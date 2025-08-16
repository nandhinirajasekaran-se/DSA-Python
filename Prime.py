import math

def prime(a):
    if(a==0 or a==1):
        return False
    elif(a==2 or a==3):
        return True
    else:
        if(a%2==0 or a%3==0):
            return False
        else:
            for i in range(5, round(math.sqrt(a)), 2):
                if(a % i==0):
                    return False

            return True


print('is the number prime? :',prime(13))