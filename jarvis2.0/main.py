import pyttsx3
import random
import speech_recognition as sr
import webbrowser
import datetime    
from plyer import notification 
import pyautogui
import wikipedia
import pywhatkit as pwk
import user_config
import smtplib, ssl
import openai_request
import image_generation
import mtranslate


  
engine = pyttsx3.init()
voices = engine.getProperty('voices')

engine.setProperty('voices', voices[0].id)
engine.setProperty('rate', 150)


engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voices', voices[1].id)
engine.setProperty('rate', 150)
def speak(audio):
    audio = mtranslate.translate(audio, to_language="hi",from_language="en-in")
    print(audio)
    engine.say(audio)
    engine.runAndWait()
    

def command():
    content=""
    while content=="":
            r = sr.Recognizer()
            with sr.Microphone() as source:
                    print("say something...")
                    audio = r.listen(source)
                    
            try:
                content = r.recognize_google(audio, language='en-in')
                content = mtranslate.translate(content, to_language="en-in")
                print("you said........")
                print("you said........ " + content)
                    
            except Exception as e:
                    print("Say that again please...")
                
    return content
def main_process():
    jarvish_chat =[]
    while True:
     request=command().lower()
     if "hello" in request:
         speak("welcome , how can i help you")
     elif "play music" in request:
         speak("playing music")
         song = random.randint(1,5)
         if song == 1:
             webbrowser.open("https://www.youtube.com/watch?v=rQkV_6sGjfk")
         elif song == 2:
                webbrowser.open("https://www.youtube.com/watch?v=szUSkYTXq7A")
         elif song == 3:
             webbrowser.open("https://www.youtube.com/watch?v=pEh_2kDfu2w")
         elif song == 4:
             webbrowser.open("https://www.youtube.com/watch?v=oNuPl06Dr_0")
         elif song == 5:
             webbrowser.open("https://www.youtube.com/watch?v=RGN57chF4q8")
             
     elif "say time" in request:       
         now_time = datetime.datetime.now().strftime("%H:%M:%S")
         speak("current time is " + str(now_time))    
     elif "say date" in request:
         now_date = datetime.datetime.now().strftime("%Y-%m-%d")
         speak("current date is " + str(now_date))
         
     elif "new task" in request:
         task = request.replace("new task", "")
         task = task.strip()
         if task != "":
             speak("adding task " + task )
             with open("todo.txt", "a") as file:
                 file.write(task + "\n")
     elif "speak task" in request:
         with open("todo.txt", "r") as file:
            speak("Work we have done today is :" + file.read())
     elif "show work" in request:
         with open("todo.txt", "r") as file:
             task = file.read()
         notification.notify(
             title="Today's Work :",
             message=task,
             timeout=10
         )
     elif "open youtube" in request:
         webbrowser.open("https://www.youtube.com")
     elif "open" in request:
         query = request.replace("open", "")
         pyautogui.press("super")
         pyautogui.typewrite(query)
         pyautogui.sleep(2)
         pyautogui.press("enter")
     elif "delete task" in request:
         with open("todo.txt", "w") as file:
             file.write("")
         speak("all tasks have been deleted")
     elif "screenshot" in request:
         screenshot = pyautogui.screenshot()
         screenshot.save("screenshot.png")
         speak("screenshot taken and saved as screenshot.png")
     elif "wikipedia" in request:
         request = request.replace("jarvish", "")
         request = request.replace("search wikipedia", "")
         result = wikipedia.summary(request, sentences=2)
         speak(result)
     elif "search google" in request:
         request = request.replace("jarvish", "")
         request = request.replace("search google", "")
         webbrowser.open("https://www.google.com/search?q=" + request)
         
     elif "send whatsapp" in request:
         pwk.sendwhatmsg("+9536954294", "Hi , how are you", 12, 5, 30)
         
     elif "send email" in request:
         
             s = smtplib.SMTP("smtp.gmail.com", 587)    
             s.starttls()
             s.login("hardikcho9536@gmail.com", user_config.gmail_passward)
             from_addr = "hardikcho9536@gmail.com"
             to_addr = "hardik.202204177@tulas.edu.in"
             subject = "Message from Jarvis"
             body = '''Hello, How are you
This is Jarvis, your personal assistant. I am here to help you with various tasks and make your life easier. If you have any questions or need assistance, feel free to ask. Have a great day!
'''
             message = f"From: {from_addr}\nTo: {to_addr}\nSubject: {subject}\n\n{body}"
             s.sendmail(from_addr, to_addr, message)
             s.quit()
             speak("email has been sent")
     elif "image" in request: 
         request = request.replace("jarvish", "")
         
         image_generation.generate_image(request)       
     elif "ask ai" in request:
         jarvish_chat=[]
         request = request.replace("jarvish", "")
         request = request.replace("ask ai", "")
         jarvish_chat.append({"role": "user", "content": request})
         response = openai_request.send_request(jarvish_chat)
         
         speak(response)
         
     elif "clear chat" in request:
         jarvish_chat=[]
         speak("chat has been cleared")  
     else: 
         
         request = request.replace("jarvish", "")
         
         
         jarvish_chat.append({"role": "user", "content": request})
            
         
           
         response = openai_request.send_request(jarvish_chat)
         jarvish_chat.append({
            "role": "assistant", "content": response
          } )
         
         speak(response)
           
main_process()

