import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from pathlib import Path

# Locate dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "movies.csv"

# Load dataset
movies = pd.read_csv(DATA_PATH)

# Display first records
print("Movie Dataset:")
print(movies.head())

# Dataset information
print("\nDataset Information:")
print(movies.info())

# Dataset summary
print("\nDataset Shape:")
print(movies.shape)

print("\nMissing Values:")
print(movies.isnull().sum())

# Feature Engineering

# Handle any missing text values
movies["genres"] = movies["genres"].fillna("")
movies["overview"] = movies["overview"].fillna("")

# Combine genres and overview
movies["combined_features"] = (
    movies["genres"] + " " + movies["overview"]
)

print("\nCombined Features:")
print(movies[["title", "combined_features"]].head())


# TF-IDF Vectorization

tfidf = TfidfVectorizer(stop_words="english")

tfidf_matrix = tfidf.fit_transform(
    movies["combined_features"]
)

print("\nTF-IDF Matrix Shape:")
print(tfidf_matrix.shape)

print("\nNumber of Unique Words:")
print(len(tfidf.get_feature_names_out()))
