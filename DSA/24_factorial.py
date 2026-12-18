# factorial
# Multiply together every whole number from 1 up to n. 
# Try it: factorial(6) → 720

def factorial(num):
    if num==0:
        return 1
    f=1
    for i in range(1,num+1):
        f*=i
    return f

print(factorial(6))