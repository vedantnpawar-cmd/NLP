
import nltk

# pip install nltk 
# nltk -> natural language toolkit

description = "My school is a wonderful place where I learn new things every day. It has many classrooms, a library, a computer lab and a big playground. My teachers are kind, helpful and caring. They teach us good habits and help us understand our lessons. I have many friends at school. We study, play and eat together. My favourite subject is English. Our school celebrates many festivals and organises different activities. I always keep my classroom clean and respect my teachers. My school teaches me discipline, honesty and kindness. I feel happy and proud to be a student of my school."

print("**************************************************")
print(description)
print("**************************************************")

# convert corpus (paragraph) into document (sentences)
sentences = nltk.sent_tokenize(description)

for sentence in sentences:
    # convert document (sentences) into words
    words = nltk.word_tokenize(sentence)
    print(words)