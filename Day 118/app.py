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
