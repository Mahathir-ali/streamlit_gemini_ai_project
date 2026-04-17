from google import genai
import os
from gtts import gTTS
import streamlit as st
import io
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


# INITIALIZING CLIENT
client = genai.Client(api_key=api_key)

# note generator

def note_generator(images):
    prompt = """ 
                Summarize the picture in note format at max 100 words, make sure to add
                  nesssary markdown and bold important key words

            """

    response = client.models.generate_content(
    model = "gemini-3-flash-preview",
    contents= [images, prompt]
    )

    return response.text




def audio_transcription(text):     
    speech = gTTS(text, lang="en", slow=False)

      # speech.save("welcome.mp3")

    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer



def quiz_generator(images, difficulty):
    prompt = """ 
                Generate 3 quizzes based on the {difficulty} selected, Make sure to add markkdown to differentiate the option. 
            """

    response = client.models.generate_content(
    model = "gemini-3-flash-preview",
    contents= [images, prompt]
    )

    return response.text