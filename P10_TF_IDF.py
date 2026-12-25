"""
fit transform will convert the document into a vector matrix
get_feature_Names_out() will display the output
TF_idf is an algorithm where there are two small algorithm that makes it TF_IDF
TF stands for term frequencies
IDF stands for inverse document frequency
"""

from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

documents =["boy good",
            "girl good",
            "boy girl good"]

vectorizer =TfidfVectorizer(use_idf=True, norm=None)

#fit and transform
tfid_matrix = vectorizer.fit_transform(documents)
print("vocabulary")
print(vectorizer.get_feature_names_out())
#convert to data frame
df=pd.DataFrame(
    tfid_matrix.toarray(),
    coloumns=vectorizer.get_feature_names_out(),
    index=["S1","S2","S3"]
    
)
print("/nTF-IDF Matrix")
print(df.round(4))#this will round up to dissmal value at 4 place