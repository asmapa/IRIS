# IRIS - Intelligent Real-Time Information System 🦾

**IRIS** is a smart system designed to assist **visually impaired individuals** by providing real-time information and guidance, helping them navigate independently and confidently.

---

## Features ✨

- **Text-to-Speech (TTS)**: Reads any text aloud.
- **Speech-to-Text (STT)**: Converts your voice commands into text.
- **OCR (Optical Character Recognition)**: Reads text from images.
- **Object Detection**: Recognizes common objects like chairs, persons, tables, and more.
- **Voice Command Recognition**: Execute actions like “Read text” or “What’s ahead” through voice commands.

---

## Project Architecture 🏗️

1. **Voice Command Recognition**
   - Listens to user’s voice commands.
   - Converts speech to text and triggers appropriate modules.

2. **Text-to-Speech Module**
   - Reads user-provided text aloud.
   - Customizable voice settings (optional).

3. **OCR Module**
   - Accepts images.
   - Extracts text from images and reads it aloud.

4. **Object Detection Module**
   - Detects common objects from live images or provided images.
   - Uses **YOLOv5 pre-trained model** for object detection.

---

## Installation 🛠️

1. Clone the repository:

```bash
git clone https://github.com/asmapa/IRIS.git
cd IRIS

Create and activate a virtual environment:

python3 -m venv .env
source .env/bin/activate   # Linux/macOS
.env\Scripts\activate      # Windows


pip install -r requirements.txt






Create and activate a virtual environment:
