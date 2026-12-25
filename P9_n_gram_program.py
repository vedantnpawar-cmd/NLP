import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import CountVectorizer

sentences =["Food is good"
            "[food is not good"]
# ---------------------------------------------
# Step 3 : Unigram
# ---------------------------------------------
print("\n========== UNIGRAM ==========")

cv = CountVectorizer(ngram_range=(1,1))

X = cv.fit_transform(sentences)

print("Vocabulary:")
print(cv.get_feature_names_out())

print("\nFeature Matrix")
print(X.toarray())

# ---------------------------------------------
# Step 3 : Unigram
# ---------------------------------------------
print("\n========== BIGRAM ==========")

cv = CountVectorizer(ngram_range=(1,2))

X = cv.fit_transform(sentences)

print("Vocabulary:")
print(cv.get_feature_names_out())

print("\nFeature Matrix")
print(X.toarray())

# ---------------------------------------------
# Step 3 : Trigram
# ---------------------------------------------
print("\n========== TRIGRAM ==========")

cv = CountVectorizer(ngram_range=(1,3))

X = cv.fit_transform(sentences)

print("Vocabulary:")
print(cv.get_feature_names_out())

print("\nFeature Matrix")
print(X.toarray())
