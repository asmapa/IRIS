from PIL import Image
import pytesseract
import pyttsx3
import traceback
import sys

# Initialize TTS engine
try:
    reader = pyttsx3.init()
except OSError:
    traceback.print_exception(*sys.exc_info())
    print("Required system library missing. On Linux, install espeak with:")
    print("sudo apt install espeak libespeak1")
    sys.exit(1)
except Exception:
    traceback.print_exception(*sys.exc_info())
    print("Something went wrong initializing pyttsx3.")
    sys.exit(1)

# Ask user for image file path
image_path = input("Enter the path of the image: ").strip()

try:
    # Open image
    img = Image.open(image_path)
    
    # Convert image to text
    text_from_image = pytesseract.image_to_string(img)
    
    if text_from_image.strip() == "":
        print("⚠️ No text found in the image!")
        sys.exit(0)
    
    print("\nText found in image:\n")
    print(text_from_image)
    
    # Speak the text
    reader.setProperty('rate', 150)
    reader.setProperty('volume', 1.0)
    voices = reader.getProperty('voices')
    reader.setProperty('voice', voices[0].id)
    
    print("\nSpeaking the text...\n")
    reader.say(text_from_image)
    reader.runAndWait()
    reader.stop()
    print("✅ Done speaking!")
    
except FileNotFoundError:
    print("❌ Image file not found. Check the path and try again.")
except Exception:
    traceback.print_exception(*sys.exc_info())
    print("Something went wrong while processing the image.")
