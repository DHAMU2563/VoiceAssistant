import datetime
import webbrowser
import os

def speak(text):
    print("Assistant:", text)
    try:
        os.system(f"powershell -c \"Add-Type –AssemblyName System.Speech; " +
                  f"(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('{text}');\"")
    except Exception:
        pass

def takeCommand():
    query = input("You: ")
    return query.lower()

def main():
    speak("Hello! How can I help you?")
    while True:
        query = takeCommand()

        if "time" in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif "open google" in query:
            webbrowser.open("https://www.google.com")
            speak("Opening Google")

        elif "wikipedia" in query:
            speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)

        elif "exit" in query or "quit" in query:
            speak("Goodbye!")
            break

        else:
            speak("Sorry, I didn’t understand that.")

if __name__ == "__main__":
    main()
