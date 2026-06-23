import pyttsx3
import msvcrt
print("availaible indexes: \n"
"0-DAVID\n"
"1-HEMANT(HINDI)"
"2-KALPANA(HINDI)\n"
"3-MARK\n"
"4-ZIRA\n")
i= int(input("Choose index: "))
if i==3:
    rate=140

def text_to_speech(file_path, output_file="output.wav", rate=160, voice_index=i):
    engine = pyttsx3.init()
    engine.setProperty("rate", rate)  # Adjust speed

    # Get available voices
    voices = engine.getProperty("voices")

    # Ensure the selected index is within the range
    if 0 <= voice_index < len(voices):
        engine.setProperty("voice", voices[voice_index].id)
        print(f"✅ Selected voice: {voices[voice_index].name}")
    else:
        print("⚠️ Invalid voice index! Using default voice.")

    # Read text from file
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    # Save speech to file
    engine.save_to_file(text, output_file)
    engine.runAndWait()

    print(f"✅ Speech saved as {output_file}")

# Call the function and specify voice index (0, 1, 2, etc.)
text_to_speech("text.txt", output_file="speech.wav", rate=160, voice_index=i)
msvcrt.getch()
