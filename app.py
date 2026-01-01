
import streamlit as st
import pickle

music = pickle.load(open('df.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(song):
    index = music[music['song'] == song].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_music_names = []
    for i in distances[1:6]:  # Top 5 excluding the input song
        recommended_music_names.append(music.iloc[i[0]].song)
    return recommended_music_names

st.title('🎧 Music Recommender System')

selected_song = st.selectbox("Select a song you like:", music['song'].values)

if st.button("Recommend"):
    recommendations = recommend(selected_song)
    st.subheader("🎵 Recommended Songs:")
    for idx, rec in enumerate(recommendations, 1):
        st.write(f"{idx}. {rec}")
