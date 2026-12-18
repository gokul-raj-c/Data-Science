# sumOfDigits
# Takes one whole number, like 4729. Add up its digits: 4 + 7 + 2 + 9. Use a loop with divide and remainder —
# don't turn the number into text.
# Try it: sumOfDigits(4729) → 22

def sumOfDigits(num):
    s=0
    while num>0:
        d=num%10
        s+=d
        num=num//10
    return s

print(sumOfDigits(4729))