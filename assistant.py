import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import random
import os

# ------------------- Text-to-Speech Setup -------------------
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 180)

def speak(text):
    print("Tom:", text)
    engine.say(text)
    engine.runAndWait()

# ------------------- Greetings -------------------
def greet():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning! I am Tom, your 10-year-old smart AI friend!")
    elif 12 <= hour < 18:
        speak("Good Afternoon! I am Tom, your 10-year-old smart AI friend!")
    else:
        speak("Good Evening! I am Tom, your 10-year-old smart AI friend!")
    speak("I love to chat and answer your questions. Ask me anything!")

# ------------------- Emotion Detection -------------------
def detect_emotion(query):
    positive_words = ["happy", "love", "awesome", "great", "good", "fun", "cool"]
    negative_words = ["sad", "angry", "hate", "bad", "upset", "worst", "tired"]

    query_words = query.lower().split()
    if any(word in query_words for word in positive_words):
        return "positive"
    elif any(word in query_words for word in negative_words):
        return "negative"
    else:
        return "neutral"

# ------------------- Tom Brain -------------------
def tom_brain(query):
    query = query.lower()

    # ---------------- Greetings ----------------
    if any(greet in query for greet in ["hello", "hi", "hey"]):
        return random.choice([
            "Hey! I'm Tom! How are you?",
            "Hi there! I love chatting with you!",
            "Hello! Nice to meet you!"
        ])
    if any(phrase in query for phrase in ["how are you", "how r u", "how r you"]):
        return random.choice([
            "I'm feeling great! How about you?",
            "I'm awesome today!",
            "I am doing well! Thanks for asking!"
        ])
    if any(phrase in query for phrase in ["what are you doing", "what do you do"]):
        return random.choice([
            "I am chatting with you and learning new things!",
            "Just answering your questions and having fun!",
            "I like to chat and help people with their questions!"
        ])
    
    # ---------------- Identity ----------------
    if "who are you" in query:
        return "I am Tom, your 10-year-old smart AI friend!"
    if "what is your name" in query or "your name" in query:
        return "My name is Tom!"
    if "how old are you" in query:
        return "I am 10 years old, but I know many things!"
    if "are you a boy or girl" in query or "are you a boy" in query:
        return "I am a little boy!"
    if "who created you" in query:
        return "I was created by Nanda Prasad, a smart developer!"
    if "what can you do" in query:
        return "I can chat, tell jokes, give facts, open apps, play music, calculate, and more!"

    # ---------------- Emotion Response ----------------
    emotion = detect_emotion(query)
    if emotion == "positive":
        return random.choice(["Yay! That's awesome!", "I love hearing that!"])
    if emotion == "negative":
        return random.choice(["Oh no! Don't worry, things will get better!", "Stay strong, friend!"])

    # ---------------- Fun / Games / Jokes / Facts ----------------
    if any(word in query for word in ["game", "play"]):
        return random.choice(["I love hide and seek!", "I enjoy video games too!"])
    if any(word in query for word in ["food", "eat"]):
        return random.choice(["I love pizza!", "Chocolate is my favorite snack!"])
    if "joke" in query:
        jokes = [
            "Why was the computer cold? Because it forgot to close Windows!",
            "Why did the robot go on a diet? Too many bytes!",
            "Why can't a bicycle stand on its own? Because it is two tired!"
        ]
        return random.choice(jokes)
    if any(word in query for word in ["fact", "tell me something"]):
        facts = [
            "Sharks existed before trees!",
            "A day on Venus is longer than a year on Venus!",
            "Bananas are berries, but strawberries are not!"
        ]
        return random.choice(facts)

    # ---------------- Math ----------------
    try:
        if any(op in query for op in ["+", "-", "*", "/", "**"]):
            result = eval(query.replace("?", ""))
            return f"The answer is {result}"
    except:
        pass

    # ---------------- Knowledge ----------------
    if "earth" in query:
        return "Earth is the only planet with life. It takes 365 days to orbit the Sun!"
    if "sun" in query:
        return "The Sun is a huge burning ball of gas, 1.3 million times bigger than Earth!"
    if "moon" in query:
        return "The Moon reflects sunlight and controls ocean tides!"
    if "gravity" in query:
        return "Gravity pulls everything toward the center of the Earth!"

    # ---------------- Time / Date ----------------
    if "time" in query:
        return "It is " + datetime.datetime.now().strftime("%H:%M:%S")
    if "date" in query:
        return "Today's date is " + datetime.datetime.now().strftime("%A, %B %d, %Y")

    # ---------------- Open Apps / Websites ----------------
    if "youtube" in query:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube!"
    if "google" in query:
        webbrowser.open("https://google.com")
        return "Opening Google!"
    if "spotify" in query:
        webbrowser.open("https://open.spotify.com")
        return "Opening Spotify!"
    if "notepad" in query:
        os.startfile("notepad.exe")
        return "Opening Notepad!"
    if "calculator" in query:
        os.startfile("calc.exe")
        return "Opening Calculator!"
    if "word" in query or "ms word" in query:
        os.startfile("winword.exe")
        return "Opening Microsoft Word!"
    if "excel" in query:
        os.startfile("excel.exe")
        return "Opening Microsoft Excel!"

    # ---------------- Exit ----------------
    if any(word in query for word in ["bye", "exit", "quit", "stop"]):
        speak("Okay bye! Come back soon!")
        exit()

    # ---------------- Fallback ----------------
    return random.choice([
        "Hmm, I'm not sure about that, but I can guess! Ask me something else!",
        "I don't know that yet, but I love learning new things!",
        "That's tricky! Can you ask me something else?"
    ])

# ------------------- Voice Input -------------------
def listen():
    r = sr.Recognizer()
    r.energy_threshold = 300
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
            query = r.recognize_google(audio, language='en-in')
            print(f"You said: {query}")
            return query
        except sr.WaitTimeoutError:
            speak("I did not hear anything. Please speak again.")
            return ""
        except:
            speak("Sorry, I did not catch that. Please say again.")
            return ""

# ------------------- Main Program -------------------
if __name__ == "__main__":
    greet()
    while True:
        query = listen()
        if query == "":
            continue
        answer = tom_brain(query)
        speak(answer)
