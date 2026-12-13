import streamlit as st
import pandas as pd
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page Configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

# Load Dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "movies.csv"

movies = pd.read_csv(DATA_PATH)

# App Title
st.title("🎬 Movie Recommendation System")
st.write("Discover movies based on genres and story descriptions.")
st.caption("Content-Based Filtering using TF-IDF and Cosine Similarity")

# Movie Selection
selected_movie = st.selectbox(
    "Select a movie:",
    movies["title"].tolist()
)

# Number of Recommendations
number_of_recommendations = st.slider(
    "Number of recommendations:",
    min_value=1,
    max_value=10,
    value=5
)


# Feature Engineering
movies["combined_features"] = (
    movies["genres"].fillna("") + " " +
    movies["overview"].fillna("")
)

# TF-IDF Vectorization
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(movies["combined_features"])

# Calculate Similarity
similarity_matrix = cosine_similarity(tfidf_matrix)

# Recommendation Button
if st.button("🎯 Get Recommendations"):

    movie_index = movies[
        movies["title"] == selected_movie
    ].index[0]

    similarity_scores = list(
        enumerate(similarity_matrix[movie_index])
    )

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = similarity_scores[
        1:number_of_recommendations + 1
    ]

    st.subheader("🍿 Recommended Movies")

    for index, score in recommendations:

        st.write(f"### 🎬 {movies.iloc[index]['title']}")
        st.write(f"Similarity Score: {score:.4f}")
        st.divider()
