import pyttsx3

def list_all_voices():
    engine = pyttsx3.init()
    voices = engine.getProperty("voices")

    print("\n🔹 Available Voices in pyttsx3:\n")
    for index, voice in enumerate(voices):
        print(f"Index {index}: {voice.name} - {voice.id}")

# Run the function
list_all_voices()
