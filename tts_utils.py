from TTS.api import TTS
import soundfile as sf
import sounddevice as sd
import os

# ✅ Use the most stable multilingual model (supports Telugu)
tts = TTS(
    model_name="tts_models/multilingual/multi-dataset/xtts_v2",
    progress_bar=True
)

def text_to_speech(text, file_path="output.wav"):
    """
    Convert Telugu text to speech and save as audio file.
    """
    tts.tts_to_file(text=text, file_path=file_path)
    print(f"✅ Audio saved as {file_path}")
    return file_path

def play_audio(file_path="output.wav"):
    """
    Play audio from a file.
    """
    if not os.path.exists(file_path):
        print("❌ Audio file not found!")
        return

    data, samplerate = sf.read(file_path)
    sd.play(data, samplerate)
    sd.wait()
