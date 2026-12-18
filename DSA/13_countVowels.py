# countVowels
# Takes some text. Count how many vowels it has (a, e, i, o, u). Capital letters count too.
# Try it: countVowels("Programming Logic") → 5

def countVowels(word):
    vowels=['a','e','i','o','u']
    c=0
    for i in word:
        if i in vowels:
            c+=1
    return c

print(countVowels("Programming Logic"))