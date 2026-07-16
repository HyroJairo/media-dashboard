import streamlit as st
import pandas as pd

# 1. Page Configuration
st.set_page_config(
    page_title="Data Analysis App",
    page_icon="👾",
    layout="wide"
)

# 2. Main Title
st.title("👾 Personal Media Tracker")
st.markdown("A simple dashboard to track and filter games and shows")

# 3. Load Data with Caching
@st.cache_data
def load_data():
    data = {
        "Title": ["Genshin Impact", "Slay the Spire", "Severance", "Balatro"],
        "Category": ["Game", "Game", "Show", "Game"],
        "Genre": ["Action RPG", "Deckbuilder", "Sci-Fi Thriller", "Deckbuilder"],
        "Status": ["Playing", "Completed", "Waiting for S2", "Playing"]
    }
    return pd.DataFrame(data)

# Initliaze the dataframe
df = load_data()

# 4. Sidebar Controls
with st.sidebar:
    st.header("🎛️ Control Panel")
    st.write("Use these filters to sort your media.")

# 5. Top-Level Metrics (KPIs)
total_items = len(df)
games_count = len(df[df["Category"] == "Game"])
shows_count = len(df[df["Category"] == "Show"])

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total Tracked", value=total_items)
with col2:
    st.metric(label="Games", value=games_count)
with col3:
    st.metric(label="Shows", value=shows_count)

st.divider()

# 6. Get Unique Filter Values
unique_genres = df["Genre"].unique()

# 7. Add Widgets Inside the Sidebar
with st.sidebar:
    # Category filter using radio buttons
    category_filter = st.radio(
        "Select Category:",
        options=["All", "Game", "Show"]
    )

    # Genre filter using a multiselect dropdown
    genre_filter = st.multiselect(
        "Select Genre(s)",
        options=unique_genres,
        default=unique_genres
    )

# 8. Apply Filter Logic to DataFrame
filtered_df = df[df["Genre"].isin(genre_filter)]

if category_filter != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category_filter]

# 9. Display the Filtered Results
st.subheader("📋 Your Curated List")
if not filtered_df.empty:
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
else:
    st.warning("No media matches your current filter criteria!")
# Temporarily display the raw data to ensure it works
# st.dataframe(df)