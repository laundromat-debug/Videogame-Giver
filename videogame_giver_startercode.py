# study_buddy_simple.py
import streamlit as st
import time
import os
from dotenv import load_dotenv
from openai import OpenAI


# OpenAI setup

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

st.set_page_config(page_title="Video Game Giver", page_icon="🕹️")
st.title("Video Game Dictionary")


# Inputs
st.sidebar.header("Videogame Conditions")

Genre = st.sidebar.selectbox ("Genre", ["Fiction","Adventure","Combat","Survival","Building",],index=0)
Skill_level = st.sidebar.slider("Skill Level", 0, 10, 6)

difficulty = st.sidebar.slider("Difficulty", 0, 15, 8)
Hours = st.sidebar.number_input("Hours available", min_value=1, max_value=72, value=25,step=5)


# Reflex rules (simple if/elif)
rule = ""
task = ""

if Skill_level>=5:
    rule = "Noob"
    task = "Offer them videogame options that are easy."

if difficulty<= 8:
    rule = "Grind too much"
    task = "Tell them to rehydrate and take a nap. Then tell them to wash their face and come back."

if Genre == "Fiction":
    task += "Offer them games like Mario Cart, Legend of Zelda, Super Mario Bros, and Rocket Leauge."

if Genre == "Adventure":
    task += "Offer them games like Minecraft, Fortnite, and Discovery games."

if Genre == "Combat":
    task += "Offer them PvP games, combat roblox games, Mech arena, Overwatch, and Fortnite."

if Genre == "Survival":
    task += "Offer them games like Minecraft, Roblox horror games, and Overwatch."

if Genre == "Building":
    task += "Offer them games like minecraft, Roblox, and online building games."

# OpenAI call
def generate_advice(Hours, difficulty, Skill_level, Genre, task):
    prompt = f"""
You are a video game suggester to gamers of all levels.

Student state:
- difficulty: {difficulty}/10
- Skill_level: {Skill_level}/100
- Difficulty: {difficulty}/15
- Hours: {Hours}/72
- Genre {Genre}

You must do this task:
{task}

Offer games to people who don't know what game they want to play.
No emojis.
"""
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
        temperature=0.7,
        max_output_tokens=250
    )
    return response.output[0].content[0].text.strip()

st.divider()
st.subheader("Coach Advice")

if st.button("Generate Advice"):
     with st.spinner("Thinking..."):
        advice = generate_advice(Genre, Hours, difficulty, Skill_level, task)
        st.write(advice)

