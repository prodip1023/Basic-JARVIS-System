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
# Logging
# ================================
LOG_DIR = "logs"
LOG_FILE_NAME = "jarvis.log"
os.makedirs(LOG_DIR, exist_ok=True)
logging.basicConfig(
    filename=os.path.join(LOG_DIR, LOG_FILE_NAME),
    level=logging.DEBUG,
    format="[%(asctime)s] %(levelname)s - %(message)s",
)

# ================================
# Environment Variables
# ================================
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# ================================
# Speech Synthesizer
# ================================
synthesizer = AVSpeechSynthesizer.alloc().init()
def speak(text):
    utterance = AVSpeechUtterance.speechUtteranceWithString_(text)
    utterance.setRate_(0.45)
    utterance.setPitchMultiplier_(1.0)
    utterance.setVolume_(1.0)
    synthesizer.speakUtterance_(utterance)
    time.sleep(0.3)

# ================================================
# Creating a function to take command from the user
# ================================================
def takeCommand():
    """
    Listen to user command and return recognized text.
    Non-blocking and stable for continuous loop.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        logging.info("Listening...")
        
        r.pause_threshold = 0.7

        try:
            audio = r.listen(source, timeout=3, phrase_time_limit=5)
        except Exception as e:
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
        logging.error(f"Error: {e}")
        return ""

# ================================
# Greetings
# ================================
def greeting():
    """
    This function is used to greet the user
    Args:
        None
    Returns:
        None
    """
    speak("Hello, I am an AI Assistant")
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning sir! How are you doing?")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon sir! How are you doing?")
    else:
        speak("Good Evening sir! How are you doing?")
    
    speak("I am an AI Assistant, how can I help you today?")

# ================================
# Play Music 
# ================================
def play_music():
    music_dir = "/Users/hackthebox/Downloads/Basic-JARVIS-System/music"
    try:
        songs = os.listdir(music_dir)

        if songs:
            random_song = random.choice(songs)
            speak(f"Playing a random song sir: {random_song}")
            subprocess.Popen(["open", os.path.join(music_dir, random_song)])
            logging.info(f"Playing music: {random_song}")
        else:
            speak("No music files found in your music directory.")

    except Exception as e:
        logging.error(f"Error in play_music: {e}")
        speak("Sorry sir, I could not find your music folder.")

# ================================
# Generative AI Response
# ================================
def generaive_response(user_input):
    genai.configure(api_key=GOOGLE_API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")
    # user_input = "what is python"
    prompt = f"Your name is AI Assistant, You act like AI Assistance, Please provide a short answer in my Qustions:{user_input}"
    response = model.generate_content(prompt)
    result = response.text
    return result


greeting()
while True:
    query = takeCommand().lower()
    # print(query)
    if "your name" in query:
        speak("I am an AI Assistant")
        logging.info("User asked about name")
    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {current_time}")
        logging.info(f"The time is {current_time}")
    elif "who made you" in query:
        speak("I was created by Prodip Sarkar.")
        logging.info("User asked about assistant's creator.")
    elif "thank you" in query:
        speak("It's my pleasure sir. Always happy to help.")
        logging.info("User expressed gratitude.")
    elif "open google" in query:
        speak("Opening Google...")
        webbrowser.open("https://www.google.com")
        logging.info("User asked to open Google.")
    elif "open youtube" in query:
        speak("Opening YouTube for you.")
        search = query.replace("open youtube", "").strip()
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        logging.info("User requested to search on YouTube.")
    elif "open linkedin" in query:
        speak("Opening Linkedin...")
        webbrowser.open("https://www.linkedin.com")
        logging.info("User asked to open Linkedin.")
    elif "open calender" in query or "google calender" in query:
        speak("Opening Google Calender")
        webbrowser.open("https://calendar.google.com")
        logging.info("User asked to open Google Calender.")
    elif "open facebook" in query:
        speak("ok sir. opening facebook")
        webbrowser.open("facebook.com")
        logging.info("User requested to open Facebook.")
    
    elif "open github" in query:
        speak("ok sir. opening github")
        webbrowser.open("github.com")
        logging.info("User requested to open GitHub.")
    # open wikipedia
    elif "wikipedia" in query:
        try:
            speak("Searching Wikipedia...")

            topic = query.replace("tell me about", "") \
                        .replace("in wikipedia", "") \
                        .replace("wikipedia", "") \
                        .strip()

            if topic == "":
                speak("Please tell me what to search on Wikipedia.")
                continue

            summary = wikipedia.summary(topic, sentences=2)

            speak("According to Wikipedia,")
            speak(summary)

        except Exception as e:
            speak("Sorry sir, I could not fetch the Wikipedia result.")
            logging.error(f"Wikipedia error: {e}")
    


    # Open calculator
    elif "open calculator" in query or "calculator" in query:
        speak("Opening Calculator...")
        subprocess.Popen(["open", "-a", "Calculator"])
        logging.info("User asked to open Calculator.")
    # Open notepad
    elif "open notepad" in query or "notepad" in query:
        speak("Opening Notepad...")
        subprocess.Popen(["open", "-a", "TextEdit"])
        logging.info("User asked to open Notepad.") 
    # Open Terminal
    elif "open terminal" in query or "open command prompt" in query:
        speak("Opening Command Prompt...")
        subprocess.Popen(["open", "-a", "Terminal"])
        logging.info("User asked to open Terminal.") 
    
    # random jokes choice
    elif "jokes" in query:
        jokes = [
            "Why don't programmers like nature? Too many bugs.",
            "I told my computer I needed a break. It said no problem, it will go to sleep.",
            "Why do Java developers wear glasses? Because they don't C sharp."
        ]
        speak(random.choice(jokes))
        logging.info("User requested a joke.")
    
    elif "play music" in query or "music" in query:
        play_music()
    
    elif "exit" in query:
        speak("Thank you for your time sir. Have a great day ahead!")
        logging.info("User exited the program.")
        exit()

    else:
        response = generaive_response(query)
        speak(response)
        logging.info("User asked for others question")
        # speak("I am sorry, I am not able to understand you")
        # logging.error("User asked about name")