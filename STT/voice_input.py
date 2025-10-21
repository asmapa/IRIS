import speech_recognition as sr
import pyttsx3

# Initialize TTS
tts = pyttsx3.init()
tts.setProperty('rate', 130)
tts.setProperty('volume', 1.0)
def speak(text):
    print("Computer:", text)
    tts.say(text)
    tts.runAndWait()

# Initialize recognizer
r = sr.Recognizer()

# Pick the correct microphone (use index from previous step)
mic_index = 0   # usually 0 for your PCH mic

speak("Hello Asma! I am ready to listen. Speak now.")

try:
    with sr.Microphone(device_index=mic_index) as source:
        r.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        audio = r.listen(source, timeout=5)  # timeout after 5 seconds if no speech
        print("Got audio, converting to text...")

        text = r.recognize_google(audio)
        print("You said:", text)
        speak(f"You said: {text}")

except sr.WaitTimeoutError:
    speak("No speech detected. Please try again.")
except sr.UnknownValueError:
    speak("Sorry, I could not understand your speech.")
except sr.RequestError as e:
    speak("Could not request results; check your internet connection.")
except Exception as e:
    speak(f"Something went wrong: {str(e)}")
