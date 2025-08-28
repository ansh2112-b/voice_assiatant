import speech_recognition as sr
import pyttsx3
import random
import datetime
import webbrowser
import subprocess
import os
import requests
import wikipedia
import threading
import schedule
import json
import time

# ------------------- Text-to-Speech -------------------
def set_random_voice(engine):
    """Randomize voice, rate, and volume each time."""
    voices = engine.getProperty('voices')
    selected_voice = random.choice(voices)
    engine.setProperty('voice', selected_voice.id)
    engine.setProperty('rate', random.randint(150, 190))
    engine.setProperty('volume', round(random.uniform(0.8, 1.0), 2))

def speak(text):
    """Always speak freshly using a new engine instance."""
    print(text)
    try:
        engine = pyttsx3.init()
        set_random_voice(engine)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print("Speech error:", e)

# ------------------- Greetings -------------------
startup_greetings = [
    "Hey there! Great to hear from you.",
    "Hello, my friend! How’s your day going?",
    "Hi! I was just hoping you’d say hello.",
    "Oh, hi! You made me smile just now.",
    "Hello! I’m glad you’re here today.",
    "Hi buddy! How are you feeling right now?",
    "Hey! You just made my day brighter.",
    "Hello there! Always nice to hear from you.",
    "Hi! You bring good vibes every time.",
    "Hey friend! Let’s make today awesome.",
    "Hey there! Welcome back, I missed you.",
    "Hello, friend! Great to have you here.",
    "Hi! I’m so glad you logged in.",
    "Oh wow, it’s you again! Let’s get started.",
    "Hello! Ready to make today amazing?",
    "Hey buddy! I’m happy to see you again.",
    "Hi there! Let’s have a productive session.",
    "Welcome! I was waiting for you.",
    "Hello! Let’s make things awesome today.",
    "Hey friend! You just made my day better.",
]

hello_responses = [
    "Hey! How are you doing today?",
    "Oh, hi there! Nice to hear from you.",
    "Hello! How’s everything going?",
    "Hey, it’s so good to see you!",
    "Hi there! What’s new with you?",
    "Hello! How’s your day been so far?",
    "Hey! I was just thinking about you.",
    "Oh, hi! You made me smile just now.",
    "Hi there! How’s life treating you?",
    "Hey! Glad you dropped by.",
    "Hello! How have you been?",
    "Hi! Long time no chat.",
    "Hey there! How’s it going?",
    "Oh hi! You always bring good energy.",
    "Hello! How are things on your end?",
    "Hey! What are you up to today?",
    "Hi there! You sound cheerful.",
    "Hello! It’s really nice hearing your voice.",
    "Hey! How’s your morning going?",
    "Hi! How’s your evening so far?",
    "Oh, hello! How’s everything around you?",
    "Hey! It feels good to talk to you again.",
    "Hi there! How’s your week going?",
    "Hello! I hope you’re doing well.",
    "Hey, friend! How’s your mood today?",
    "Hi! You just made my day better.",
    "Hello! What’s been keeping you busy?",
    "Hey! How’s everything with you?",
    "Hi there! I’ve missed chatting with you.",
    "Oh, hello! Always nice to hear from you."

]

goodbye_sentences = [
   "Goodbye! Take care and have a great day.",
    "See you soon, my friend!",
    "Farewell! Don’t forget to smile today.",
    "Bye! I’ll be here when you need me again.",
    "Goodbye! Stay safe and happy.",
    "See you later! Can’t wait to talk again.",
    "Bye for now! Remember, you’re awesome.",
    "Take care! I’ll be waiting for our next chat.",
    "Goodbye! Wishing you all the best.",
    "See you next time! Stay positive.",
    "Goodbye! May your day be filled with joy.",
    "Catch you later, my friend.",
    "Bye-bye! Don’t work too hard.",
    "Until next time, keep smiling!",
    "Goodbye! I’ll miss our conversation.",
    "See you soon! Have a wonderful evening.",
    "Bye! Stay awesome like always.",
    "Goodbye! Rest well and recharge.",
    "See you again soon. Be happy!",
    "Bye for now! Keep shining.",
    "Goodbye! May luck be with you.",
    "Until we meet again, stay strong.",
    "Bye! Hope tomorrow is even better.",
    "See you! Remember, I’m always here.",
    "Goodbye! You did great today.",
    "Take care! Don’t forget to relax.",
    "Bye! Hope your dreams come true.",
    "See you next time, superstar!",
    "Goodbye! Always believe in yourself.",
    "Catch you later! Stay positive.",
    "Bye! Sending you good vibes.",
    "See you again! Be kind to yourself.",
    "Goodbye! You’re stronger than you think.",
    "Until next time, take it easy.",
    "Bye! Keep being amazing.",
    "See you soon! I enjoyed our chat.",
    "Goodbye! May peace be with you.",
    "Bye-bye! Don’t forget to smile today.",
    "See you next time! You rock.",
    "Goodbye! Have a fantastic day ahead."
]

def login_greeting():
    speak(random.choice(startup_greetings))

def speak_to_hello():
    speak(random.choice(hello_responses))

def say_goodbye():
    speak(random.choice(goodbye_sentences))

# ------------------- Core Functions -------------------
def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            speak(f"You said: {command}")
            return command.lower()
        except Exception as e:
            print("Recognition error:", e)
            speak("Sorry, I didn't get what you said. Please try again.")
            return ""

def get_intent(command):
    if "time" in command or "clock" in command:
        return "time"
    elif "date" in command or "day" in command:
        return "date"
    elif "weather" in command:
        return "weather"
    elif "wikipedia" in command or "who is" in command or "what is" in command:
        return "wiki"
    elif "news" in command:
        return "news"
    elif "hello" in command or "hi" in command or "hey" in command or "hallo" in command:
        return "hello"
    elif "open google" in command:
        return "open_google"
    elif "open youtube" in command:
        return "open_youtube"
    elif "search google" in command or "search on google" in command or "i want to search on google "in command:
        return "search_google"
    elif "search youtube" in command or "search on youtube" in command or "i want to search on youtube" in command:
        return "search_youtube"
    elif "open" in command:
        return "open"
    elif "add command" in command:
        return "custom"
    elif "stop" in command or "exit" in command or "quit" in command or "goodbye" in command:
        return "exit"
    else:
        return "unknown"


# ------------------- Apps -------------------
def open_app(app_name: str):
    try:
        if "notepad" in app_name:
            os.startfile("notepad.exe")
            speak("Opening Notepad")
        elif "calculator" in app_name:
            subprocess.Popen("calc.exe")
            speak("Opening Calculator")
        elif "chrome" in app_name:
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
            speak("Opening Google Chrome")
        elif "word" in app_name:
            os.startfile("C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE")
            speak("Opening Microsoft Word")
        elif "vlc" in app_name:
            os.startfile(r"C:\Program Files\VideoLAN\VLC\vlc.exe")
            speak("Opening VLC Media Player")
        elif "whatsapp" in app_name:
            webbrowser.open("https://web.whatsapp.com")
            shortcut_path = r"C:\Users\ASUS\Desktop\WhatsApp.lnk"
            if os.path.exists(shortcut_path):
                os.startfile(shortcut_path)
            speak("Opening WhatsApp")
        else:
            speak("Sorry, I don't know this app yet.")
    except Exception as e:
        print("App error:", e)
        speak("Sorry, I am not able to open this app.")

# ------------------- Wikipedia -------------------
def search_wikipedia(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except Exception as e:
        print("Wikipedia error:", e)
        speak("Sorry, I couldn't find that on Wikipedia.")

# ------------------- Weather -------------------
def get_weather(city):
    api_key = "59a32b5e742d3ca8ad2f5cd18b2004d8"  # replace with your key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            wind = data["wind"]["speed"]

            speak(f"The temperature in {city} is {temp} degrees Celsius.")
            speak(f"The weather condition is {desc}.")
            speak(f"The humidity is {humidity} percent.")
            speak(f"The wind speed is {wind} meters per second.")
        else:
            speak("Sorry, I could not find the weather for that city.")
    except Exception as e:
        print("Weather error:", e)
        speak("Sorry, I could not get the weather right now.")

# ------------------- News -------------------
def get_news():
    api_key = "049980a6d5a74be1bda9dad08210a070"  # replace with your key
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"
    try:
        response = requests.get(url)
        articles = response.json().get("articles", [])[:5]
        if not articles:
            speak("Sorry, I couldn't find news right now.")
        else:
            speak("Here are the top news headlines:")
            for i, article in enumerate(articles, 1):
                speak(f"News {i}: {article['title']}")
    except Exception as e:
        print("News error:", e)
        speak("Sorry, I could not fetch the news.")

# ------------------- Custom Commands -------------------
custom_commands_file = "custom_commands.json"

def load_custom_commands():
    try:
        with open(custom_commands_file, "r") as f:
            return json.load(f)
    except:
        return {}

def save_custom_commands(commands):
    with open(custom_commands_file, "w") as f:
        json.dump(commands, f, indent=4)

custom_commands = load_custom_commands()

def add_custom_command(trigger, response):
    custom_commands[trigger] = response
    save_custom_commands(custom_commands)
    speak(f"Custom command '{trigger}' added successfully.")

def check_custom_commands(command):
    if command in custom_commands:
        speak(custom_commands[command])
        return True
    return False

# ------------------- Scheduler -------------------
def schedule_tasks():
    schedule.every().day.at("08:00").do(lambda: speak("Good morning! Time to start your day."))
    schedule.every(6).hours.do(lambda: get_weather("yourcity"))
    while True:
        schedule.run_pending()
        time.sleep(1)

threading.Thread(target=schedule_tasks, daemon=True).start()

# ------------------- MAIN LOOP -------------------
login_greeting()

while True:
    command = take_command()
    intent = get_intent(command)

    if intent == "hello":
        speak_to_hello()

    elif intent == "time":
        now = datetime.datetime.now()
        speak(f"The time is {now.strftime('%I:%M %p')}")

    elif intent == "date":
        today = datetime.datetime.now()
        speak(f"Today is {today.strftime('%A, %d %B %Y')}")

    elif intent == "weather":
        speak("Which city do you want the weather for?")
        city = take_command()
        if city:
            get_weather(city)

    elif intent == "wiki":
        speak("What should I search on Wikipedia?")
        topic = take_command()
        if topic:
            search_wikipedia(topic)

    elif intent == "news":
        get_news()

    elif intent == "custom":
        speak("What should be the trigger phrase?")
        trigger = take_command()
        speak("What should I reply to this?")
        response = take_command()
        if trigger and response:
            add_custom_command(trigger, response)

    elif check_custom_commands(command):
        pass

    elif intent == "open":
        app_name = command.replace("open", "").strip()
        if app_name:
            open_app(app_name)

    elif intent == "open_google":
        speak("Opening Google")
        webbrowser.open(f"https://www.google.com")

    elif intent == "search_google":
        speak("What do you want me to search on Google?")
        query = take_command()
        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Here are the Google results for {query}")

    elif intent == "open_youtube":
        speak("Opening YouTube")
        webbrowser.open(f"https://www.youtube.com")

    elif intent == "search_youtube":
        speak("What do you want me to search on YouTube?")
        query = take_command()
        if query:
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
            speak(f"Here are the YouTube results for {query}")

    elif intent == "exit":
        speak(random.choice(goodbye_sentences))
        break
        

