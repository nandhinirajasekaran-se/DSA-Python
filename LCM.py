def gcm(a,b):
    if(b==0):
        return a
    else:
        return gcm(b,a%b)

def lcm(a,b):
    return a*b/gcm(a,b)

print('Least common factor:',lcm(100,200))