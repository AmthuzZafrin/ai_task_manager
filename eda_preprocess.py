import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import nltk, re, os
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")

df = pd.read_csv("data/task_data.csv")

df['description_length'] = df['description'].apply(len)

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def clean(text):
    text = re.sub(r'\W+', ' ', text.lower())
    tokens = word_tokenize(text)
    tokens = [lemmatizer.lemmatize(w) for w in tokens if w not in stop_words]
    return " ".join(tokens)

df['clean_description'] = df['description'].apply(clean)

df.to_csv("data/cleaned_task_data.csv", index=False)
print("✅ Cleaned data saved")


