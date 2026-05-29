import streamlit as st
import pandas as pd
from PIL import Image



st.set_page_config(page_title="MetaFit", page_icon="🏋️")

st.title("🏋️ MetaFit")

img=Image.open('metafit3.png')
st.image(img)

df = pd.read_csv("cleaned_workout_data.csv")


st.sidebar.header("Select Your Preferences")

level = st.sidebar.selectbox(
    "Choose Fitness Level",
    sorted(df["Level"].dropna().unique())
)

bodypart = st.sidebar.selectbox(
    "Choose Target Body Part",
    sorted(df["BodyPart"].dropna().unique())
)

equipment = st.sidebar.selectbox(
    "Choose Equipment",
    sorted(df["Equipment"].dropna().unique())
)

if st.sidebar.button("Generate Workout Plan"):

    filtered_df = df[
        (df["Level"] == level) &
        (df["BodyPart"] == bodypart) &
        (df["Equipment"] == equipment)
    ]

    st.subheader("🏆 Recommended Exercises")

    if filtered_df.empty:
        st.warning("No exercises found for selected options 😕")
    else:

        for i, row in filtered_df.head(5).iterrows():
            st.markdown(f"### 🏋️ {row['Title']}")
            st.write(f"**Type:** {row['Type']}")
            st.write(f"**Equipment:** {row['Equipment']}")
            st.write(f"**Level:** {row['Level']}")
            st.write(f"**Rating:** {row['Rating']}")
            st.write("---")