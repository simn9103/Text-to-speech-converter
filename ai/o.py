from gtts import gTTS
import os

def hindi_tts(file_path, output_file="hindi_speech.mp3", rate="fast"):
    # Read text from file
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read().strip()

    if not text:
        print("⚠️ The input file is empty!")
        return

    # Adjust speed based on rate parameter
    if rate == "fast":
        slow = False  # Faster speech
    elif rate == "slow":
        slow = True   # Slower speech
    else:
        slow = False  # Normal speech

    # Generate speech
    tts = gTTS(text=text, lang="hi", slow=slow)
    tts.save(output_file)
    print(f"✅ Hindi speech saved as {output_file}")

    # Play the audio file (Windows: start, Linux/macOS: open)
    os.system(f"start {output_file}")  # Windows
    # os.system(f"open {output_file}")  # macOS
    # os.system(f"xdg-open {output_file}")  # Linux

# Example Usage
hindi_tts("hinditxt.txt", rate="fast")  # Change "fast", "slow", or "normal"
