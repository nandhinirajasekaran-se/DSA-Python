def gcm(a,b):
    if(b==0):
        return a
    else:
        return gcm(b,a%b)

print('Greatest common factor:',gcm(15,12))