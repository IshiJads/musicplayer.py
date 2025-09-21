from tkinter import *
from tkinter import messagebox
import tkinter as tk
from tkinter import filedialog
import pygame
pygame.mixer.init()
import os
from tkinter import PhotoImage
from PIL import Image, ImageTk

GUI = Tk()
image = Image.open("viynl.jpg")
image = ImageTk.PhotoImage(image)
image_label = Label(GUI,image = image)
image_label.place(relwidth = 1, relheight = 1)

#GUI.config(background="lightblue")
GUI.title("Quiz Game")
GUI.geometry("500x400")

playlist = []
current_index = 0
paused = False

def Music():
    global current_index, playlist
    files = filedialog.askopenfilenames(filetypes = [("Audio Files", "*.mp3 *.wav *.ogg")])
    if files:
        playlist = list(files)
        current_index = 0
        song.config(text = os.path.basename(playlist[current_index]))

def Play_Music():
    global current_index, playlist, paused
    if paused:
        pygame.mixer.music.unpause()
        paused = False
    else:
        pygame.mixer.music.load(playlist[current_index])
        pygame.mixer.music.play()

def Stop():
    global current_index, playlist
    pygame.mixer.music.stop()

def Back():
    global current_index, playlist
    if playlist and current_index>0:
        current_index-=1
        Play_Music()

def Next():
    global current_index, playlist
    if playlist and current_index<len(playlist):
        current_index+=1
        Play_Music()

def Pause():
    global current_index, playlist, paused
    pygame.mixer.music.pause()
    paused = True

def Volume(value):
    volume = float(value) / 100
    pygame.mixer.music.set_volume(volume)

song = Label(GUI, text="No Songs Loaded",bg="lightblue", fg="navy",font=("Arial", 20, "bold"))
song.place(x=140, y=50)

load_button = tk.Button(GUI, text="Load", width=12, highlightbackground="white", fg="navy", font=("Arial", 14),command = Music)
load_button.place(x=100, y=100)

play_button = tk.Button(GUI, text="Play ⏸", width=12, highlightbackground="white", fg="navy", font=("Arial", 14),command = Play_Music)
play_button.place(x=100, y=150)

stop_button = tk.Button(GUI, text="Stop ⏹", width=12, highlightbackground="white", fg="navy", font=("Arial", 14), command = Stop)
stop_button.place(x=100, y=200)

prev_button = tk.Button(GUI, text="Prev ⏮", width=12, highlightbackground="white", fg="navy", font=("Arial", 14), command = Back)
prev_button.place(x=250, y=100)

pause_button = tk.Button(GUI, text="Pause ▶️", width=12, highlightbackground="white", fg="navy", font=("Arial", 14), command = Pause)
pause_button.place(x=250, y=150)

next_button = tk.Button(GUI, text="Next ⏭", width=12, highlightbackground="white", fg="navy", font=("Arial", 14),command = Next)
next_button.place(x=250, y=200)

sound = Label(GUI, text="Volume",bg="lightblue", fg="navy",font=("Arial", 20, "bold"))
sound.place(x=205, y=260)

size=Scale(GUI,from_=1, to=100, orient = HORIZONTAL , command = Volume)
size.place(x=205, y=300) 

GUI.mainloop()