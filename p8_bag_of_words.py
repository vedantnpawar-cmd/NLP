"""
The bag of words is a technique use for encoding
It takes the whole sentence as a single token
Reducing the complexitiy shown in one-hot-encoder
Maintaining simplicity
CountVectorizer convert the words written into a vector form of matrix
using array to undestand the words to the machine through binary
"""
from sklearn.feature_extraction.text import CountVectorizer

sentences = ["food is good",
             "food is bad",
             "food is not bad"]

cv = CountVectorizer()

X = cv.fit_transform(sentences)

print("Vocabulary:")
print(cv.vocabulary_)

print("Bag of Words Matrix:")
print(X.toarray())