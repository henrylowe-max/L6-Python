string = str(input("enter sentence: "))
word = string.split(" ")
string2 = ""
stack = []

for aWord in word:
    stack.append(aWord)
    
revSentence = []
while len(stack) > 0:
    revSentence.append(stack.pop())

print(" ".join(revSentence))
