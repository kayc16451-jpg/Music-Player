import os, sys
import customtkinter as ctk
from tkinter import filedialog, messagebox, Menu, Toplevel
import pygame
from mutagen.mp3 import MP3
from mutagen.id3 import ID3
from PIL import Image, ImageTk
import io
import json
import random

# Global variables
songs = []
queue = []
current_index = -1
is_playing = False
is_paused = False
shuffle_mode = False
repeat_mode = False
mini_mode = False
volume = 0.5
playlist_file = "playlist.json"

# Initialize Pygame
pygame.init()
pygame.mixer.init()

pygame.mixer.music.set_volume(volume)

# Appearance
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")
#testing git and github integration
app = ctk.CTk()
app.geometry("1400x800")
app.title("Gbedu Music Player")
app.minsize(1000, 600)

# Load icon if exists
try:
    app.iconbitmap("logo.ico")
except:
    pass

# Functions
def format_time(seconds):
    if seconds < 0:
        return "0:00"
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    return f"{minutes}:{seconds:02d}"

def load_playlist():
    global songs
    try:
        with open(playlist_file, 'r') as f:
            songs = json.load(f)
        update_playlist_display()
    except:
        pass

def save_playlist():
    try:
        with open(playlist_file, 'w') as f:
            json.dump(songs, f)
    except:
        pass

def add_folder():
    folder = filedialog.askdirectory()
    if folder:
        for root, dirs, files in os.walk(folder):
            for file in files:
                if file.lower().endswith(('.mp3', '.wav', '.flac')):
                    path = os.path.join(root, file)
                    if path not in songs:
                        songs.append(path)
        update_playlist_display()
        save_playlist()

def add_files():
    files = filedialog.askopenfilenames(filetypes=[("Audio Files", "*.mp3 *.wav *.flac")])
    for file in files:
        if file not in songs:
            songs.append(file)
    update_playlist_display()
    save_playlist()

def update_playlist_display():
    for widget in song_scrollable.winfo_children():
        widget.destroy()
    song_buttons.clear()
    for i, song in enumerate(songs):
        btn = ctk.CTkButton(song_scrollable, text=os.path.basename(song), width=280, height=35,
                            command=lambda idx=i: play_song(idx), anchor="w")
        btn.pack(pady=1, fill="x")
        btn.bind("<Button-3>", lambda e, idx=i: show_context_menu(e, idx))
        song_buttons.append(btn)

def show_context_menu(event, index):
    menu = Menu(app, tearoff=0)
    menu.add_command(label="Play", command=lambda: play_song(index))
    menu.add_command(label="Add to Queue", command=lambda: add_to_queue(index))
    menu.add_command(label="Remove from Playlist", command=lambda: remove_from_playlist(index))
    menu.post(event.x_root, event.y_root)

def remove_from_playlist(index):
    if 0 <= index < len(songs):
        del songs[index]
        update_playlist_display()
        save_playlist()

def add_to_queue(index):
    if 0 <= index < len(songs):
        queue.append(songs[index])
        update_queue_display()

def update_queue_display():
    for widget in queue_scrollable.winfo_children():
        widget.destroy()
    for i, song in enumerate(queue):
        btn = ctk.CTkButton(queue_scrollable, text=os.path.basename(song), width=280, height=35,
                            command=lambda idx=i: play_from_queue(idx), anchor="w")
        btn.pack(pady=1, fill="x")

def play_from_queue(index):
    global current_index
    if 0 <= index < len(queue):
        song_path = queue[index]
        if song_path in songs:
            current_index = songs.index(song_path)
        else:
            current_index = -1
        play_song_by_path(song_path)

def search_playlist():
    query = search_entry.get().lower()
    for btn in song_buttons:
        text = btn.cget("text").lower()
        if query in text:
            btn.pack(pady=1, fill="x")
        else:
            btn.pack_forget()

def load_song_info(index):
    if 0 <= index < len(songs):
        song_path = songs[index]
        try:
            audio = MP3(song_path, ID3=ID3)
            title = audio.tags.get("TIT2")
            artist = audio.tags.get("TPE1")
            album = audio.tags.get("TALB")
            length = audio.info.length

            song_title_label.configure(text=title.text[0] if title else os.path.basename(song_path))
            artist_label.configure(text=artist.text[0] if artist else "Unknown Artist")
            album_label.configure(text=album.text[0] if album else "Unknown Album")
            total_time = length
            progress_bar.configure(to=total_time)
            time_label.configure(text=f"0:00 / {format_time(total_time)}")
            for tag in audio.tags.values():
                if tag.FrameID == "APIC":
                    album_art = tag.data
                    image = Image.open(io.BytesIO(album_art))
                    ctk_image = ctk.CTkImage(image, size=(250, 250))
                    album_cover_label.configure(image=ctk_image, text="")
                    album_cover_label.image = ctk_image  # Keep reference
            else:
                album_cover_label.configure(image=None, text="")
        except:
            song_title_label.configure(text=os.path.basename(song_path))
            artist_label.configure(text="Unknown Artist")
            album_label.configure(text="Unknown Album")
            album_cover_label.configure(image="", text="🎵")

def play_song(index):
    global current_index, is_playing, is_paused
    if 0 <= index < len(songs):
        current_index = index
        song_path = songs[index]
        pygame.mixer.music.load(song_path)
        pygame.mixer.music.play()
        is_playing = True
        is_paused = False
        play_pause_btn.configure(text="⏸")
        load_song_info(index)
        update_button_highlights()

def play_song_by_path(song_path):
    pygame.mixer.music.load(song_path)
    pygame.mixer.music.play()
    is_playing = True
    is_paused = False
    play_pause_btn.configure(text="⏸")
    load_song_info(songs.index(song_path) if song_path in songs else -1)

def play_pause():
    global is_paused
    if is_playing:
        if is_paused:
            pygame.mixer.music.unpause()
            is_paused = False
            play_pause_btn.configure(text="⏸")
        else:
            pygame.mixer.music.pause()
            is_paused = True
            play_pause_btn.configure(text="▶")

def stop():
    global is_playing, is_paused
    pygame.mixer.music.stop()
    is_playing = False
    is_paused = False
    play_pause_btn.configure(text="▶")
    progress_bar.set(0)
    time_label.configure(text="0:00 / 0:00")

def next_song():
    if songs:
        if shuffle_mode:
            new_index = random.randint(0, len(songs) - 1)
        else:
            new_index = (current_index + 1) % len(songs)
        play_song(new_index)

def prev_song():
    if songs:
        new_index = (current_index - 1) % len(songs)
        play_song(new_index)

def seek(event=None):
    if is_playing:
        pos = progress_bar.get()
        pygame.mixer.music.set_pos(pos)

def update_progress():
    if is_playing and not is_paused:
        pos = pygame.mixer.music.get_pos()
        if pos != -1:
            pos = pos / 1000
            time_label.configure(text=f"{format_time(pos)} / {format_time(progress_bar.cget('to'))}")
    app.after(1000, update_progress)

def check_song_end():
    if not pygame.mixer.music.get_busy() and is_playing:
        if queue:
            play_from_queue(0)
            queue.pop(0)
            update_queue_display()
        elif repeat_mode:
            play_song(current_index)
        else:
            next_song()
    app.after(100, check_song_end)

def set_volume(val):
    global volume
    volume = float(val)
    pygame.mixer.music.set_volume(volume)

def toggle_shuffle():
    global shuffle_mode
    shuffle_mode = not shuffle_mode
    shuffle_btn.configure(fg_color="green" if shuffle_mode else "transparent")

def toggle_repeat():
    global repeat_mode
    repeat_mode = not repeat_mode
    repeat_btn.configure(fg_color="green" if repeat_mode else "transparent")

def update_button_highlights():
    for i, btn in enumerate(song_buttons):
        if i == current_index:
            btn.configure(fg_color="green", text_color="white")
        else:
            btn.configure(fg_color="transparent", text_color="white")

def toggle_theme():
    current = ctk.get_appearance_mode()
    if current == "Dark":
        ctk.set_appearance_mode("Light")
    else:
        ctk.set_appearance_mode("Dark")


def on_key_press(event):
    if event.keysym == "space":
        play_pause()
    elif event.keysym == "Right":
        next_song()
    elif event.keysym == "Left":
        prev_song()

# UI Layout
# Top bar
top_frame = ctk.CTkFrame(app, height=50)
top_frame.pack(fill="x", padx=10, pady=5)

title_label = ctk.CTkLabel(top_frame, text="🎵 Gbedu Music Player", font=("Arial", 18, "bold"))
title_label.pack(side="left", padx=10)


theme_btn = ctk.CTkButton(top_frame, text="🌙", width=40, command=toggle_theme)
theme_btn.pack(side="right", padx=5)

# Main content
main_frame = ctk.CTkFrame(app)
main_frame.pack(fill="both", expand=True, padx=10, pady=5)

# Left sidebar - Playlist and Queue
sidebar = ctk.CTkTabview(main_frame, width=320)
sidebar.pack(side="left", fill="y", padx=5, pady=5)

# Playlist tab
playlist_tab = sidebar.add("Playlist")
search_entry = ctk.CTkEntry(playlist_tab, placeholder_text="Search songs...")
search_entry.pack(pady=5, padx=5, fill="x")
search_entry.bind("<KeyRelease>", lambda e: search_playlist())

song_scrollable = ctk.CTkScrollableFrame(playlist_tab, width=300, height=400)
song_scrollable.pack(fill="both", expand=True, padx=5, pady=5)

add_folder_btn = ctk.CTkButton(playlist_tab, text="Add Folder", command=add_folder)
add_folder_btn.pack(pady=5)

add_files_btn = ctk.CTkButton(playlist_tab, text="Add Files", command=add_files)
add_files_btn.pack(pady=5)

# Queue tab
queue_tab = sidebar.add("Queue")
queue_scrollable = ctk.CTkScrollableFrame(queue_tab, width=300, height=400)
queue_scrollable.pack(fill="both", expand=True, padx=5, pady=5)

clear_queue_btn = ctk.CTkButton(queue_tab, text="Clear Queue", command=lambda: [queue.clear(), update_queue_display()])
clear_queue_btn.pack(pady=5)

# Center - Now Playing
center_frame = ctk.CTkFrame(main_frame)
center_frame.pack(side="left", fill="both", expand=True, padx=5, pady=5)

album_cover_label = ctk.CTkLabel(center_frame, text="🎵", font=("Arial", 100))
album_cover_label.pack(pady=20)

song_title_label = ctk.CTkLabel(center_frame, text="No song loaded", font=("Arial", 24, "bold"))
song_title_label.pack(pady=5)

artist_label = ctk.CTkLabel(center_frame, text="", font=("Arial", 16))
artist_label.pack(pady=2)

album_label = ctk.CTkLabel(center_frame, text="", font=("Arial", 16))
album_label.pack(pady=2)

# Progress and time
progress_frame = ctk.CTkFrame(center_frame)
progress_frame.pack(fill="x", padx=20, pady=10)

time_label = ctk.CTkLabel(progress_frame, text="0:00 / 0:00", font=("Arial", 12))
time_label.pack(side="right")

progress_bar = ctk.CTkSlider(progress_frame, from_=0, to=100, command=seek)
progress_bar.pack(fill="x", padx=10)
progress_bar.set(0)

# Volume
volume_frame = ctk.CTkFrame(center_frame)
volume_frame.pack(pady=10)

ctk.CTkLabel(volume_frame, text="🔊", font=("Arial", 14)).pack(side="left", padx=5)
volume_slider = ctk.CTkSlider(volume_frame, from_=0, to=1, command=set_volume)
volume_slider.pack(side="left", fill="x", expand=True, padx=10)
volume_slider.set(volume)

# Bottom controls
controls_frame = ctk.CTkFrame(app, height=80)
controls_frame.pack(fill="x", padx=10, pady=5)

buttons_frame = ctk.CTkFrame(controls_frame)
buttons_frame.pack(pady=10)

shuffle_btn = ctk.CTkButton(buttons_frame, text="🔀", width=50, command=toggle_shuffle)
shuffle_btn.grid(row=0, column=0, padx=10)

prev_btn = ctk.CTkButton(buttons_frame, text="⏮", width=50, command=prev_song)
prev_btn.grid(row=0, column=1, padx=10)

play_pause_btn = ctk.CTkButton(buttons_frame, text="▶", width=60, command=play_pause)
play_pause_btn.grid(row=0, column=2, padx=10)

next_btn = ctk.CTkButton(buttons_frame, text="⏭", width=50, command=next_song)
next_btn.grid(row=0, column=3, padx=10)

stop_btn = ctk.CTkButton(buttons_frame, text="⏹", width=50, command=stop)
stop_btn.grid(row=0, column=4, padx=10)

repeat_btn = ctk.CTkButton(buttons_frame, text="🔁", width=50, command=toggle_repeat)
repeat_btn.grid(row=0, column=5, padx=10)

# Global variables for buttons
song_buttons = []

# Bind keys
app.bind_all("<space>", on_key_press)
app.bind_all("<Left>", on_key_press)
app.bind_all("<Right>", on_key_press)

# Load playlist on start
load_playlist()

# Start updates
update_progress()
check_song_end()

app.mainloop()