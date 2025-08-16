
n=999987
temp=n
rev=0

while(temp>0):
    rev = rev*10+ temp%10
    print(rev)
    temp = (temp-(temp%10))/10

print("rev:",rev)