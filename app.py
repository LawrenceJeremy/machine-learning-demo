import speech_recognition as sr
import threading
import string
import os

r = sr.Recognizer()
stop_recording = False
spoken_text = ""

# ===== FILE PATH =====
txt_path = "dataset/sample1.txt"

# ===== LOAD EXPECTED TEXT =====
with open(txt_path, "r", encoding="utf-8") as f:
    expected_text = f.read().strip()

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = " ".join(text.split())
    return text.split()

def listen_manual():
    global spoken_text, stop_recording
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("\nRecording... Start reading. Press ENTER when done.\n")
        while not stop_recording:
            try:
                audio = r.listen(source, timeout=None)  # **manual stop only**
                text = r.recognize_google(audio)
                spoken_text += " " + text
            except sr.UnknownValueError:
                pass
            except sr.RequestError as e:
                print("Request error:", e)

def compute_score(expected_text, spoken_text):
    expected_words = clean_text(expected_text)
    spoken_words = clean_text(spoken_text)

    correct = sum(1 for i in range(min(len(expected_words), len(spoken_words)))
                  if expected_words[i] == spoken_words[i])

    accuracy = (correct / len(expected_words)) * 100
    return round(accuracy, 2)

# ===== MAIN =====
print("========== READING TEST ==========\n")
print("READ THIS:\n")
print(expected_text)

spoken_text = ""
stop_recording = False

input("\nPress ENTER to start recording...")

thread = threading.Thread(target=listen_manual)
thread.start()

input("\nPress ENTER to stop recording...\n")
stop_recording = True
thread.join()

print("\nTranscript:")
print(spoken_text.strip())

score = compute_score(expected_text, spoken_text)
print("\n========== RESULT ==========")
print("Score:", score, "%")
