import speech_recognition as sr
import pyttsx3
from datetime import datetime
def speak(text):
    engine=pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()
def get_audio():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("??? speak now...")
        audio=r.listen(source)
        try:
            command=r.recognize_google(audio)
            print(f" You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print("??? Sorry, I did not get that.")
        except sr.Requesterror as e:
            print(f"??? API Error {e}")
    return ""
def respond_to_command(command):
    if "hello" in command:
        speak("Hi there! How can I help you today?")
    elif "your name" in command:
        speak("I am your python voice assistance")
    elif "time" in command:
        now=datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "exit" in command or "stop" in command:
        speak("goodbye!")
        return False
    elif "date" in command:
        today=datetime.now().strftime("%B %d, %Y")
        speak(f"Todays date is {today}")
    elif "what can you do? " in command:
        speak("I can tell you about todays date, time and also have conversations with you.")
    elif "Recommend me some activities and inspiratonal movies" in command:
        speak("If you are looking for some creative activities then you can try painting, creative writing, gardening, drawing, baking, cooking, DIY projects, hiking, skiing or photography or designing clothes. As for inspirational movies, i recommend taare zameen par, 3 idiots, janan, 12 fail, the pursuit of happyness, freedom writers, the blind side, slumdog millionaire, a beautiful mind and the theory of everything.")
    elif "thank you" in command:
        speak("You are welcome!")
    elif "what new foods should I try?" in command:
        speak("You should try sushi, ramen, tacos, falafel, kimchi, paella, pho, bibimbap, shakshuka,ceviche, biryani, nihari, pulao, moussaka, goulash, and baklava.")
    else:
        speak("I am not sure how to help with that.")
    return True
def main():
    speak("Voice assistant activated. Say something!")
    while True:
        command=get_audio()
        if command and not respond_to_command(command):
            break
if __name__=="__main__":
    main()
