import speech_recognition as sr

stt = sr.Recognizer()
with  sr.Microphone() as source:
    stt.pause_threshold = 2
    audio = stt.listen(source)
    
text = stt.recognize_google(audio, language = "fa-IR")

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(text)
    f.close()