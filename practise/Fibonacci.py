def fibonacci(n):
    a,b=0,1
    result = []
    for _ in range(n):
        result.append(a)
        a,b = b,a+b

    return result

print(fibonacci(10))

def fibonacciRecursive(n):
    if (n<=1):
        return n
    return fibonacciRecursive(n-1)+fibonacciRecursive(n-2)

print([fibonacciRecursive(i) for i in range(10)])

