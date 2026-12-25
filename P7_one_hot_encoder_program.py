"""
OneHotEncoder is use to convert the words or an array in an vector form(matrix)
SO it will be easy to understand and work on machine learning


"""

# pip install scikit-learn

from sklearn.preprocessing import OneHotEncoder
from nltk import word_tokenize
import numpy as np

statement = "Food is not bad"

word_list = word_tokenize(statement)

print(word_list)

# Convert list into a 2D NumPy array
words_array = np.array(word_list).reshape(-1, 1)

print(words_array)

# create object of one hot encoder
encoder = OneHotEncoder(
    categories=[word_list],
    sparse_output=False)

encoded = encoder.fit_transform(words_array)

print(encoded)