word=input("please enter any word: ")
reverse=" "
for i in word:
    reverse=i+reverse
print(f"the original string is {word}")
print(f"the reversed string is: {reverse}")