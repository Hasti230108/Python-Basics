# Day 118 – Movie Recommendation System 

## Project Overview
A content-based Movie Recommendation System built using Python and Machine Learning. It recommends movies based on similarities in their genres and story descriptions.

## Features
- Loads and processes a movie dataset using Pandas.
- Combines movie genres and overviews into a single feature.
- Uses TF-IDF Vectorization to convert text into numerical features.
- Calculates movie similarity using Cosine Similarity.
- Recommends movies based on the selected movie.
- Provides an interactive Streamlit interface.
- Allows users to select a movie and choose the number of recommendations.
- Displays similarity scores for recommended movies.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

## How It Works
1. The movie dataset is loaded using Pandas.
2. Genres and overviews are combined into a single feature.
3. TF-IDF converts the text into numerical vectors.
4. Cosine Similarity measures the similarity between movies.
5. The system ranks movies based on similarity scores.
6. Streamlit displays the recommendations interactively.

## Dataset
The project uses a small sample dataset containing 15 movies with their titles, genres, and overviews.

## Learning Outcomes
- Understanding content-based recommendation systems.
- Working with text preprocessing and TF-IDF.
- Applying cosine similarity.
- Building an interactive ML application using Streamlit.

## Limitations
- Uses a small sample dataset.
- Recommendations depend only on movie text features.
- Does not consider user ratings or viewing history.

## Disclaimer
This project is an educational implementation of a content-based recommendation system. Its recommendations are based on textual similarity and may not always reflect actual viewer preferences.
