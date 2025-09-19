import speech_recognition as sr
from datetime import datetime

# Variations of chest pain
CHEST_PAIN_KEYWORDS = [
    "chest pain",
    "pain in my chest",
    "pressure in chest",
    "tightness in chest",
    "chest hurts",
    "hurting in chest",
    "discomfort in chest"
]

def detect_chest_pain(user_text):
    """
    Detect all chest-pain keywords present in the text.
    """
    user_text = user_text.lower()
    found_keywords = [phrase for phrase in CHEST_PAIN_KEYWORDS if phrase in user_text]

    if found_keywords:
        return f"Symptoms detected: {', '.join(found_keywords)}"
    else:
        return "No chest pain mentioned"

def log_result(user_text, result):
    """
    Append result to a log file with timestamp.
    """
    with open("symptom_log.txt", "a") as f:
        f.write(f"[{datetime.now()}]\n")
        f.write("Patient said: " + user_text + "\n")
        f.write("Result: " + result + "\n\n")

def listen_or_type():
    recognizer = sr.Recognizer()

    choice = input("Type 'voice' to speak or 'text' to type symptoms: ").strip().lower()

    if choice == "voice":
        try:
            with sr.Microphone() as source:
                print("Please say your symptoms (e.g., 'I have chest pain'):")
                audio = recognizer.listen(source)
                text = recognizer.recognize_google(audio)
                print("You said:", text)
                result = detect_chest_pain(text)
                print("Triage result:", result)
                log_result(text, result)
        except sr.UnknownValueError:
            print("Sorry, I couldn't understand the audio.")
        except sr.RequestError:
            print("Speech recognition service unavailable.")
        except OSError:
            print("Microphone not found. Use 'text' option instead.")

    elif choice == "text":
        text = input("Please type your symptoms: ")
        result = detect_chest_pain(text)
        print("Triage result:", result)
        log_result(text, result)

    else:
        print("Invalid choice. Please enter 'voice' or 'text'.")

if __name__ == "__main__":
    listen_or_type()
