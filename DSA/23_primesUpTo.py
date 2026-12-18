# primesUpTo
# Give back a list of all the prime numbers from 2 up to n. Use the 
# writing that logic again.
# Try it: primesUpTo(20) → [2, 3, 5, 7, 11, 13, 17, 19]

def primesUpTo(num):
    prime_list=[]
    if num<2:
        return []
    for i in range(2,num+1):
        is_prime=True
        for j in range(2,i):
            if i%j==0:
                is_prime=False
                break
        if is_prime:
            prime_list.append(i)
    return prime_list

print(primesUpTo(20))
                