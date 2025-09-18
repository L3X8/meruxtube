import streamlit as st
import yt_dlp
import os

st.title("🎶 Descargador de Música en MP3")

# Carpeta temporal de salida
carpeta_salida = "mp3_youtube"
if not os.path.exists(carpeta_salida):
    os.makedirs(carpeta_salida)

# Campo de texto para el link
link = st.text_input("👉 Pega un link de YouTube:")

if st.button("Descargar"):
    if link:
        try:
            opciones = {
                'format': 'bestaudio/best',
                'outtmpl': f'{carpeta_salida}/%(title)s.%(ext)s',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            }

            with yt_dlp.YoutubeDL(opciones) as ydl:
                info = ydl.extract_info(link, download=True)
                nombre_archivo = ydl.prepare_filename(info).replace(".webm", ".mp3").replace(".m4a", ".mp3")

            st.success("✅ Descarga completada!")
            st.audio(nombre_archivo)

            with open(nombre_archivo, "rb") as f:
                st.download_button("⬇️ Descargar MP3", f, file_name=os.path.basename(nombre_archivo))

        except Exception as e:
            st.error(f"❌ Error: {e}")
