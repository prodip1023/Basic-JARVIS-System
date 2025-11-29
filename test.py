import speech_recognition as sr
# import pyttsx3
import logging
import os
import datetime
import wikipedia
import webbrowser
import random
import subprocess



# Configure logging
LOG_DIR = "logs"
LOG_FILE_NAME = "jarvis.log"

os.makedirs(LOG_DIR, exist_ok=True)
log_path = os.path.join(LOG_DIR, LOG_FILE_NAME)
logging.basicConfig(
    filename=log_path,
    level=logging.DEBUG,
    format="[%(asctime)s] %(levelname)s - %(message)s",
)

# Activating voice from our system
import time
from AVFoundation import AVSpeechSynthesizer, AVSpeechUtterance

def speak(text):
    synthesizer = AVSpeechSynthesizer.alloc().init()
    utterance = AVSpeechUtterance.speechUtteranceWithString_(text)
    utterance.setRate_(0.5)          # speaking speed
    utterance.setPitchMultiplier_(1) # pitch
    synthesizer.speakUtterance_(utterance)
    

# Test
speak("Hello, this is AV Speech Synthesizer speaking from Python.")
time.sleep(19)

# from AVFoundation import AVSpeechSynthesisVoice

# voices = AVSpeechSynthesisVoice.speechVoices()
# for v in voices:
#     print(v.identifier(), v.language())



