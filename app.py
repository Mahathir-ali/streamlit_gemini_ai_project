import streamlit as st
from api_call import note_generator, audio_transcription,quiz_generator
from PIL import Image

# title
st.title("Note Summary anf Quiz Generator")
st.markdown("upload upto 3 images to generate note summary and quiz")
st.divider()


with st.sidebar:
    st.header("Controls")

    # Images
    images = st.file_uploader(
        "Upload your Photos",
        type=["jpg","jpeg", "png"],
        accept_multiple_files=True
    )
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)
        
    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            col = st.columns(len(images))
            st.subheader("Your uploaded image")

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)
    


    # Difficulty

    selected_option = st.selectbox(
        "Enter the difficulty of your Quiz",
        ("Easy", "Medium", "Hard"),
        index = None
    )


    pressed = st.button("Click the button to Generate", type="primary")



if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select a difficulty level")

    if images and selected_option:
        # note
        with st.container(border=True):
            st.subheader("Your Note")
            with st.spinner("GEMINI Geting Your Notes Ready"):
                generated_note = note_generator(pil_images)
                st.markdown(generated_note)


        # Audio
        with st.container(border=True):
            st.subheader("Audio Transcription")
            with st.spinner("GEMINI Generating Your Audio "):
                # clearing the markdown from audio
                generated_note = generated_note.replace("#", "")
                generated_note = generated_note.replace("*", "")
                generated_note = generated_note.replace("-", "")
                generated_note = generated_note.replace("'", "")
                generated_note = generated_note.replace("", "")
                audio_transcript = audio_transcription(generated_note)
                st.audio(audio_transcript)
        # Quiz

        with st.container(border=True):
            st.subheader(f"Quiz Difficulty ({selected_option} )")
            with st.spinner("GEMINI Geting Your Quiz Ready"):
                quizzes = quiz_generator(pil_images, selected_option)
                st.markdown(quizzes)