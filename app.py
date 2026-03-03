import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wavfile
import speech_recognition as sr
import os

fs = 16000  # sampling rate
r = sr.Recognizer()

# Path sa txt file
txt_file = os.path.join("dataset", "sample.txt")

# Load and display text
if os.path.exists(txt_file):
    with open(txt_file, "r", encoding="utf-8") as f:
        text_to_read = f.read()
    print("===== Text to Read =====")
    print(text_to_read)
    print("========================\n")
else:
    print(f"File {txt_file} not found.\n")

while True:
    input("Press Enter to start recording...")

    print("Recording... Speak now!")
    recording = sd.rec(int(60 * fs), samplerate=fs, channels=1)  # max 60 sec
    print("Press Enter to stop recording...")
    input()
    sd.stop()

    # Save temp wav
    wavfile.write("temp.wav", fs, (recording * 32767).astype(np.int16))

    # Transcribe
    try:
        with sr.AudioFile("temp.wav") as source:
            audio = r.record(source)
            text = r.recognize_google(audio)
            print("===== Transcription =====")
            print(text)
            print("========================\n")
    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))