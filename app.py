import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wavfile
import speech_recognition as sr

fs = 16000  # sampling rate
r = sr.Recognizer()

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
            print("You said:", text)
    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))