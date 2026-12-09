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

# Calculate Cosine Similarity

similarity_matrix = cosine_similarity(tfidf_matrix)

print("\nSimilarity Matrix Shape:")
print(similarity_matrix.shape)

# Display similarity scores for the first movie
print("\nSimilarity Scores for Interstellar:")
print(similarity_matrix[0])

# Display movie titles alongside scores
similarity_scores = list(enumerate(similarity_matrix[0]))

similarity_scores = sorted(
    similarity_scores,
    key=lambda x: x[1],
    reverse=True
)

print("\nMovies Similar to Interstellar:")

for index, score in similarity_scores[1:6]:
    print(f"{movies.iloc[index]['title']}: {score:.4f}")
