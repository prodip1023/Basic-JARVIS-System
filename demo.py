import speech_recognition as sr
import logging
import os
import datetime
import webbrowser
import random
import subprocess
import wikipedia
import time
from AVFoundation import AVSpeechSynthesizer, AVSpeechUtterance
from dotenv import load_dotenv
import google.generativeai as genai

# ================================
# Logging Setup
# ================================
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, "jarvis.log"),
    level=logging.DEBUG,
    format="[%(asctime)s] %(levelname)s - %(message)s"
)

# ================================
# Load Environment Variables
# ================================
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# ================================
# Text-to-Speech (macOS)
# ================================
synthesizer = AVSpeechSynthesizer.alloc().init()
def speak(text):
    utter = AVSpeechUtterance.alloc().initWithString_(text)
    utter.setRate_(0.5)
    utter.setPitchMultiplier_(1.0)
    utter.setVolume_(1.0)

    synthesizer.speakUtterance_(utter)

    # Wait until it finishes
    while synthesizer.isSpeaking():
        time.sleep(0.1)



# ================================
# Speech Recognition
# ================================
def takeCommand():
    """Listen for voice commands and return recognized text."""
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        logging.info("Listening...")

        r.pause_threshold = 0.7

        try:
            audio = r.listen(source, timeout=3, phrase_time_limit=5)
        except Exception:
            print("Listening timeout...")
            return ""

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-IN')
        print(f"User said: {query}")
        logging.info(f"User said: {query}")
        return query.lower()

    except Exception as e:
        print("Say that again please...")
        logging.error(f"Recognition error: {e}")
        return ""


# ================================
# Greetings
# ================================
def greeting():
    speak("Hello, I am your AI Assistant.")

    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning sir! How are you?")
    elif hour < 18:
        speak("Good Afternoon sir! How are you?")
    else:
        speak("Good Evening sir! How are you?")

    speak("How can I help you today?")


# ================================
# Play Music
# ================================
def play_music():
    music_dir = "/Users/hackthebox/Downloads/Basic-JARVIS-System/music"

    try:
        songs = os.listdir(music_dir)

        if not songs:
            speak("No music files found in your music folder.")
            return

        random_song = random.choice(songs)
        speak(f"Playing: {random_song}")
        subprocess.Popen(["open", os.path.join(music_dir, random_song)])

    except Exception as e:
        logging.error(f"Music error: {e}")
        speak("Sorry sir, I could not access your music folder.")


# ================================
# Gemini AI Response
# ================================
def generative_response(text):
    genai.configure(api_key=GOOGLE_API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"You are an AI Assistant. Give a short answer: {text}"

    response = model.generate_content(prompt)
    return response.text


# ================================
# Main Assistant Loop
# ================================
greeting()

while True:
    query = takeCommand()

    if not query:
        continue

    # ============================
    # Direct Responses
    # ============================
    if "your name" in query:
        speak("My name is AI Assistant.")
    
    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {current_time}")

    elif "who made you" in query:
        speak("I was created by Prodip Sarkar.")

    elif "thank you" in query:
        speak("It's my pleasure sir.")

    # ============================
    # Website Commands
    # ============================
    elif "open google" in query:
        speak("Opening Google.")
        webbrowser.open("https://google.com")

    elif "open youtube" in query:
        speak("Opening YouTube.")
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in query:
        speak("Opening LinkedIn.")
        webbrowser.open("https://linkedin.com")

    elif "open facebook" in query:
        speak("Opening Facebook.")
        webbrowser.open("https://facebook.com")

    elif "open github" in query:
        speak("Opening GitHub.")
        webbrowser.open("https://github.com")

    elif "open calendar" in query or "google calendar" in query:
        speak("Opening Google Calendar.")
        webbrowser.open("https://calendar.google.com")

    # ============================
    # Wikipedia Search
    # ============================
    elif "wikipedia" in query:
        try:
            speak("Searching Wikipedia...")

            topic = (
                query.replace("tell me about", "")
                     .replace("in wikipedia", "")
                     .replace("wikipedia", "")
                     .strip()
            )

            if topic == "":
                speak("Please specify what to search on Wikipedia.")
                continue

            summary = wikipedia.summary(topic, sentences=2)

            speak("According to Wikipedia,")
            speak(summary)

        except Exception as e:
            logging.error(f"Wikipedia error: {e}")
            speak("Sorry sir, I could not get the Wikipedia result.")

    # ============================
    # Apps
    # ============================
    elif "open calculator" in query:
        speak("Opening Calculator.")
        subprocess.Popen(["open", "-a", "Calculator"])

    elif "open notepad" in query or "notepad" in query:
        speak("Opening TextEdit.")
        subprocess.Popen(["open", "-a", "TextEdit"])

    elif "open terminal" in query:
        speak("Opening Terminal.")
        subprocess.Popen(["open", "-a", "Terminal"])

    # ============================
    # Fun
    # ============================
    elif "joke" in query:
        jokes = [
            "Why don't programmers like nature? Too many bugs.",
            "My computer told me it needed a break, then it went to sleep.",
            "Java developers wear glasses because they don't C sharp."
        ]
        speak(random.choice(jokes))

    elif "play music" in query:
        play_music()

    elif "exit" in query or "quit" in query:
        speak("Thank you sir. Shutting down.")
        
        # Make sure speech finishes BEFORE the program stops
        while synthesizer.isSpeaking():
            time.sleep(0.1)

        break


    # ============================
    # AI fallback
    # ============================
    else:
        response = generative_response(query)
        speak(response)
