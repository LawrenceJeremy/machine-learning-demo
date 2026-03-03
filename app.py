import speech_recognition as sr
import threading
import string

r = sr.Recognizer()

# ===== DATASET (Auto Order) =====
dataset = [
    "Today was a productive day I finished my tasks early and I felt proud of my progress",
    "Learning takes time and patience but consistent effort leads to improvement",
    "Success does not happen overnight it requires discipline and dedication"
]

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = " ".join(text.split())
    return text.split()

def listen_continuous():
    global spoken_text, stop_recording

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("\nRecording... Start reading.\n")

        while not stop_recording:
            try:
                audio = r.listen(source)
                text = r.recognize_google(audio)
                spoken_text += " " + text
            except:
                pass

def compute_score(expected_text, spoken_text):
    expected_words = clean_text(expected_text)
    spoken_words = clean_text(spoken_text)

    correct = 0
    for i in range(min(len(expected_words), len(spoken_words))):
        if expected_words[i] == spoken_words[i]:
            correct += 1

    accuracy = (correct / len(expected_words)) * 100
    return round(accuracy, 2)

# ===== MAIN =====
print("========== READING ASSESSMENT ==========\n")

paragraph_scores = []

for index, paragraph in enumerate(dataset, start=1):

    print(f"\n--- PARAGRAPH {index} ---")
    print("\nREAD THIS:\n")
    print(paragraph)

    spoken_text = ""
    stop_recording = False

    input("\nPress ENTER to start recording...")

    thread = threading.Thread(target=listen_continuous)
    thread.start()

    input("Press ENTER to stop recording...\n")
    stop_recording = True
    thread.join()

    print("\nTranscript:")
    print(spoken_text.strip())

    score = compute_score(paragraph, spoken_text)
    paragraph_scores.append(score)

    print(f"Paragraph {index} Score: {score}%")

# ===== FINAL RESULTS =====
average_score = sum(paragraph_scores) / len(paragraph_scores)

print("\n========== FINAL RESULTS ==========")
print("Paragraph Scores:", paragraph_scores)
print("Final Average Score: {:.2f}%".format(average_score))