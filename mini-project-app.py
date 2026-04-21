import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# load data
def load_data():
    df = pd.read_csv("spotify.csv")
    df = df.dropna()
    return df

df = load_data()


# title
st.header("Analisis Dashboard Netflix")
st.write("Analisis Data Musik Pada Spotify")

# logo
LOGO = "logo_spo.png"

# sidebar
st.sidebar.image(LOGO, width = 200)

# filter
album = st.sidebar.selectbox("pilih", df['album_type'].unique())

# preview data 10 rows
st.subheader("Data Preview")
filtered_df = df[df["album_type"] == album ] 
st.dataframe(filtered_df.head(100))


# distribusi top 10 artist
st.subheader("Distribusi Top 10 Artist")
artist_counts = filtered_df['artist_name'].value_counts().head(10)

fig1, ax1 = plt.subplots()
artist_counts.plot(kind='bar', color = "black", ax=ax1)
st.pyplot(fig1)

# proporsi lagu explicit vs non explicit
st.subheader("Proporsi lagu explicit vs non explicit")
explicit_counts = filtered_df['explicit'].value_counts()

fig2, ax2 = plt.subplots()
explicit_counts.plot(kind='pie', colors = ["forestgreen","limegreen"], autopct='%1.1f%%')
st.pyplot(fig2)


# history popularity
st.subheader("History Popularity")
popular_counts = filtered_df['track_popularity'].value_counts()

fig3, ax3 = plt.subplots()
popular_counts.plot(kind='hist', color = "black", bins = 12, ax=ax3)
st.pyplot(fig3)


# top 10 genree
st.subheader("Distribusi Top 10 Genre")
artist_counts = filtered_df['artist_genres'].value_counts().head(10)

fig1, ax4 = plt.subplots()
artist_counts.plot(kind='barh', color = "limegreen", ax=ax4)
st.pyplot(fig1)
