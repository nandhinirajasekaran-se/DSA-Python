
def palindromCheck(str, i):
    if(i> len(str)/2):
        return "true"
    else:
        return str[i]==str[len(str)-i-1] and palindromCheck(str, i+1)



print(palindromCheck("malalnam",0))



