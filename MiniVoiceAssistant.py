import win32com.client as wincl
import datetime
import webbrowser

spk = wincl.Dispatch("SAPI.SpVoice")

def speak(text):
    print("Jarvis:", text)
    spk.Speak(text)

def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("Hello Kalyani, I am your assistant")

def take_command():
    cmd = input("You: ")
    return cmd.lower()

greet()

while True:
    command = take_command()

    if "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")

    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
        
    elif "instagram" in command:
        speak("opening Instagram")
        webbrowser.open("https://instagram.com")

    elif "exit" in command or "bye" in command:
        speak("Goodbye!")
        break

    else:
        speak("Sorry, I did not understand")