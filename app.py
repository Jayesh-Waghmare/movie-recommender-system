import streamlit as st
import pickle
import gzip
import pandas as pd
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("TMDB_API_KEY")

@st.cache_resource
def load_data():
    with gzip.open('movie_dict.pkl.gz', 'rb') as f:
        movies_dict = pickle.load(f)

    with gzip.open('similarity.pkl.gz', 'rb') as f:
        similarity = pickle.load(f)

    movies = pd.DataFrame(movies_dict)
    return movies, similarity

movies, similarity = load_data()


@st.cache_data
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return "https://via.placeholder.com/500x750?text=No+Image"

        data = response.json()

        if data.get('poster_path'):
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        else:
            return "https://via.placeholder.com/500x750?text=No+Poster"

    except requests.exceptions.RequestException:
        return "https://via.placeholder.com/500x750?text=Connection+Error"
    
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        # Fetch poster from API
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'Type or select a movie from the dropdown',
    movies['title'].values
)

if st.button('Recommend'):

    with st.spinner("Finding similar movies... 🎬"):
        names, posters = recommend(selected_movie_name)

    cols = st.columns(len(names))  

    for col, name, poster in zip(cols, names, posters):
        with col:
            st.caption(name)
            st.image(poster, width="stretch")