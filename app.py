import streamlit as st
import pandas as pd
import pickle
import requests
import time
import os
import gdown

@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):

    url = "https://api.themoviedb.org/3/movie/{}".format(movie_id)

    for attempt in range(3):
        try:
            response = requests.get(
                url,
                params={
                    "api_key": "8265bd1679663a7ea12ac168da84d2e8",
                    "language": "en-US"
                },
                timeout=20
            )

            response.raise_for_status()
            data = response.json()

            if data.get('poster_path'):
                return "https://image.tmdb.org/t/p/w500" + data['poster_path']

            return None

        except requests.exceptions.RequestException:
            if attempt < 2:
                time.sleep(2)

    return None



def recommend (movie):

    movie_index = movies[movies ['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(list(enumerate (distances)), reverse=True, key=lambda x: x[1]) [1:6]

    recommended_movies = []


    recommended_movies_posters = []

    for i in movies_list:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(movies.iloc[i[0]].title)

        #fetch poster from API
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters

movies_dict = pickle.load(open('movie_dict.pkl','rb'))

movies = pd. DataFrame(movies_dict)

@st.cache_resource
def load_similarity():

    file_path = 'similarity.pkl'

    if not os.path.exists(file_path):
        gdown.download(
            id='1U5BMod3gy0IO0OC65zcZTJKdOZoBx2wX',
            output=file_path,
            quiet=False
        )

    with open(file_path, 'rb') as file:
        return pickle.load(file)


similarity = load_similarity()

st.title('Movie Recommender System')

selected_movie_name = st.selectbox(

'How would you like to be contacted?',

movies['title'].values)

if st.button('Recommend'):

    names,posters = recommend (selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])
    with col2:
        st.text(names[1])
        st.image(posters[1])
    with col3:
        st.text(names[2])
        st.image(posters[2])
    with col4:
        st.text(names[3])
        st.image(posters[3])
    with col5:
        st.text(names[4])
        st.image(posters[4])

