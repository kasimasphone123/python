def factorial(x):
    '''this is a recursive functionto find the factorial of an interger'''
    if x==0 or x==1:
        return 1
    else:
        return x *factorial(x-1)
print(factorial.__doc__)
print("thefactorial of 0:", factorial(0))
print("thefactorial of 1:", factorial(1))
print("thefactorial of 2:", factorial(2))
print("thefactorial of 3:", factorial(3))