
def printInOrder(n):
    if(n<=0):
        return
    else:
        print(n)
        printInOrder(n-1)
        #print(n)


printInOrder(5)



