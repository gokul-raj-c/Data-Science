# isPrime
# Give back 
# true if the number is prime — meaning nothing divides into it evenly except 1 and itself. Anything
# below 2 is not prime.
# Try it: isPrime(29) → true  ·  isPrime(1) → false

def isPrime(num):
    if num<2:
        return False
    for i in range(2,num//2):
        if num%i==0:
            return False
    return True

print(isPrime(29))