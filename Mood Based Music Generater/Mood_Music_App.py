import streamlit as st
from transformers import pipeline
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# -------------------- CONFIG --------------------
CLIENT_ID = "519ca3bd3fa145319547fc985b4c5578"
CLIENT_SECRET = "a49201ed07e14539a2b2f9d78e7a6be8"

# -------------------- SETUP --------------------
# Load ML model for emotion detection
emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base")

# Spotify API setup
auth_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
sp = spotipy.Spotify(auth_manager=auth_manager)

# -------------------- STREAMLIT UI --------------------
st.title("🎧 Mood-based Music Playlist Generator")
st.write("Enter how you're feeling, and we'll generate a music list to match your mood and language!")

# --- User inputs ---
user_input = st.text_input("How are you feeling today?")
language = st.selectbox("Preferred Language for Songs:", ["English", "Hindi", "Tamil", "Telugu", "Kannada", "Malayalam", "Punjabi", "Korean", "Japanese", "Spanish"])

if user_input and language:
    # Predict mood
    prediction = emotion_classifier(user_input)[0]
    mood = prediction['label'].lower()
    confidence = round(prediction['score'] * 100, 2)

    st.success(f"Predicted Mood: **{mood.capitalize()}** ({confidence}%)")

    # Dynamic search query: combine mood + language
    search_query = f"{mood} {language} songs"

    # Get tracks from Spotify
    results = sp.search(q=search_query, type="track", limit=10)

    st.subheader(f"🎶 {language} Songs for Your Mood ({mood.capitalize()}):")

    if results['tracks']['items']:
        for idx, track in enumerate(results['tracks']['items']):
            name = track['name']
            artist = track['artists'][0]['name']
            url = track['external_urls']['spotify']
            st.write(f"{idx+1}. [{name} by {artist}]({url})")
    else:
        st.warning("No results found. Try a different language or mood!")
