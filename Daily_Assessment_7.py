# 1.count words in sentence

text = "I love learning Python programming"
word = text.split()
print(len(word))

# 2.remove all space
text = "I love learning Python programming"
word = "".join(text.split())
word1 = text.replace(" ","")
word2 = ""
for i in text:
    if i.isalpha():
        word2 += i
        
print(word)
print(word1)
print(word2)

# 3.capitalize each tile without using title
text = "i love learning python programming"

for i in text.split():
    word = i.capitalize()
    print(word,end=" ")


# longest word and smallest in sentance
text = "i love learning python programming"
word = text.split()

big_word=word[i]
small_word = word[i]

for i in range(len(word)):
    
    if len(word[i]) > len(big_word):
        big_word = word[i]
        
    if len(word[i]) < len(small_word):
        small_word = word[i]
        
print(big_word)
print(small_word)

# reverse the word order
text = "programming"
reverse = ""
# len(text) = 11-1 = 10 range is (10,-1,-1)
for char in range(len(text)-1,-1,-1):
    reverse += text[char]
print(reverse)

# reverse the word order
text = "programming"
reverse = text[::-1]
reverse1 = "".join(text[::-1])
reverse2 = reversed(text) 

for i in reverse2:
    print(i, end="")
    
print("\n",reverse)
print(reverse1)


# Fibonacci series
a=0
b=1
for i in range(10):
    print(a, end=" ")
    c = a+b
    a=b
    b=c
print(c)

# counting vowels
text = "programming"
count = 0
consounts = 0
for i in text:
    if i in "aeiou":
        count += 1
    else:
        consounts += 1
print(count)
print(consounts)

#leap year
year = int(input("Enter a year:"))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not Leap Year")

# natural number
n = int(input("enter a number"))
total = 0
for i in range(1,n+1):
    total = total+i
print(total)
