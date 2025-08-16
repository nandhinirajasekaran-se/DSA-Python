import math
from unicodedata import digit

digits=0
n=999987

if(n==0):
    digits=digits+1

while(n > 0 ):
    n=(n-(n%10))/10
    digits+=1

print(digits)