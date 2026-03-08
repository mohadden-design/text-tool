import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog
import pyttsx3
from googletrans import Translator, LANGUAGES
from gtts import gTTS
import PyPDF2

# ---------- APP SETTINGS ---------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Text Tool")
app.geometry("1100x600")

# ---------- HEADER ---------- #

header = ctk.CTkFrame(app,height=70)
header.pack(fill="x")

title = ctk.CTkLabel(
    header,
    text="TEXT TOOL PRO",
    font=("Segoe UI",22,"bold")
)

title.pack(side="left",padx=20,pady=20)

# ---------- LANGUAGE SELECT ---------- #

input_lang = ctk.CTkComboBox(
    header,
    values=list(LANGUAGES.values()),
    width=140
)
input_lang.set("english")
input_lang.pack(side="left",padx=10)

output_lang = ctk.CTkComboBox(
    header,
    values=list(LANGUAGES.values()),
    width=140
)
output_lang.set("urdu")
output_lang.pack(side="left",padx=10)

# ---------- DARK MODE BUTTON ---------- #

def toggle_mode():
    if ctk.get_appearance_mode()=="Dark":
        ctk.set_appearance_mode("light")
    else:
        ctk.set_appearance_mode("dark")

mode_btn = ctk.CTkButton(
    header,
    text="Toggle Mode",
    width=120,
    command=toggle_mode
)

mode_btn.pack(side="right",padx=20)

# ---------- MAIN FRAME ---------- #

main = ctk.CTkFrame(app)
main.pack(fill="both",expand=True,padx=20,pady=20)

# ---------- INPUT TEXT ---------- #

input_box = ctk.CTkTextbox(
    main,
    width=650,
    height=200,
    font=("Consolas",12)
)

input_box.grid(row=0,column=0,padx=10,pady=10)

# ---------- OUTPUT TEXT ---------- #

output_box = ctk.CTkTextbox(
    main,
    width=650,
    height=200,
    font=("Consolas",12)
)

output_box.grid(row=1,column=0,padx=10,pady=10)

# ---------- CONTROL PANEL ---------- #

panel = ctk.CTkFrame(main,width=250)
panel.grid(row=0,column=1,rowspan=2,padx=20,pady=10)

# Voice

voice = ctk.CTkComboBox(panel,values=["Male","Female"])
voice.set("Male")
voice.pack(pady=10)

# Speed

speed = ctk.CTkSlider(panel,from_=0.5,to=2)
speed.set(1)
speed.pack(pady=10)

# ---------- FUNCTIONS ---------- #

def speak():

    text = input_box.get("1.0","end")

    engine = pyttsx3.init()
    rate = int(150 * speed.get())
    engine.setProperty("rate",rate)

    voices = engine.getProperty("voices")

    if voice.get()=="Male":
        engine.setProperty("voice",voices[0].id)
    else:
        engine.setProperty("voice",voices[1].id)

    engine.say(text)
    engine.runAndWait()

def translate():

    text = input_box.get("1.0","end")

    translator = Translator()

    src = input_lang.get()
    dest = output_lang.get()

    src_code=[k for k,v in LANGUAGES.items() if v==src][0]
    dest_code=[k for k,v in LANGUAGES.items() if v==dest][0]

    result = translator.translate(text,src=src_code,dest=dest_code)

    output_box.delete("1.0","end")
    output_box.insert("end",result.text)

def save_audio():

    text=input_box.get("1.0","end")

    file=filedialog.asksaveasfilename(defaultextension=".mp3")

    if file:

        tts=gTTS(text=text,lang="en")
        tts.save(file)

# ---------- BUTTONS ---------- #

speak_btn = ctk.CTkButton(panel,text="Speak",command=speak)
speak_btn.pack(pady=10)

translate_btn = ctk.CTkButton(panel,text="Translate",command=translate)
translate_btn.pack(pady=10)

save_btn = ctk.CTkButton(panel,text="Save MP3",command=save_audio)
save_btn.pack(pady=10)

app.mainloop()