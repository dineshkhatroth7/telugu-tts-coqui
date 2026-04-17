from tts_utils import text_to_speech, play_audio

def main():
    print("Welcome to Telugu TTS Project (Recruiter Demo)")
    print("Type 'exit' to quit.\n")

    while True:
        text = input("Enter Telugu text: ")
        if text.lower() == "exit":
            break
        file_name = "examples/output.wav"
        text_to_speech(text, file_name)
        play_audio(file_name)

if __name__ == "__main__":
    main()
