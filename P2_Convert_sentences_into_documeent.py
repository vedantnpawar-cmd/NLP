
import nltk

# pip install nltk 
# nltk -> natural language toolkit

description = "My school is a wonderful place where I learn new things every day."

print("**************************************************")
print(description)
print("**************************************************")

# convert document (sentences) into words
words = nltk.word_tokenize(description)

for word in words:
    print(word)