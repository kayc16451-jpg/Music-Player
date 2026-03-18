# Gbedu Music Player

A modern, feature-rich music player built with Python, featuring an intuitive UI and comprehensive playback controls.

## 🎵 Features

- **Modern UI/UX**: Clean, dark-themed interface with CustomTkinter for a professional look.
- **Playlist Management**: Add folders or individual files, search songs, persistent playlist storage.
- **Queue System**: Separate queue tab for managing playback order. Songs added to the queue play automatically in sequence after the current song ends, with played songs removed from the queue.
- **Advanced Controls**: Play/pause, stop, next/previous, shuffle, repeat modes.
- **Seekable Progress Bar**: Real-time progress with time display and seeking capability.
- **Volume Control**: Adjustable volume slider.
- **Metadata Display**: Song title, artist, album, and album art extraction.
- **Mini Player Mode**: Toggle to a compact window for multitasking.
- **Theme Toggle**: Switch between dark and light modes.
- **Keyboard Shortcuts**: Space for play/pause, arrow keys for navigation.
- **Multi-Format Support**: MP3, WAV, FLAC files.
- **Right-Click Menus**: Context menus for playlist actions.

## 🛠️ Technologies Used

### Core Libraries
- **Python 3.x**: The programming language used for development.
- **CustomTkinter**: Modern, customizable Tkinter wrapper for the GUI. Provides beautiful, themed widgets.
- **Pygame**: Handles audio playback, mixing, and basic audio controls.
- **Mutagen**: Extracts metadata (ID3 tags) from audio files, including album art.
- **Pillow (PIL)**: Processes and displays album art images.
- **Tkinter**: Built-in Python library for file dialogs and additional UI elements.

### Additional Modules
- **os**: For file system operations and path handling.
- **io**: For handling byte streams (used with album art).
- **json**: For saving and loading the playlist persistently.
- **random**: For shuffle mode functionality.

## 📋 Requirements

- Python 3.6 or higher
- Required packages:
  ```
  pip install customtkinter pygame mutagen pillow
  ```

## 🚀 Installation & Usage

1. **Clone or Download**: Place the `music.py` file in your desired directory.

2. **Install Dependencies**:
   ```
   pip install customtkinter pygame mutagen pillow
   ```

3. **Run the Application**:
   - On Windows: Use `pythonw music.py` to launch the GUI (avoids console window).
   - On other systems: `python music.py`

4. **First Use**:
   - Click "Add Folder" or "Add Files" to load your music library.
   - Use the playlist tab to browse and play songs.
   - Right-click songs to add them to the queue for sequential playback.
   - The queue tab shows upcoming tracks, which play automatically after the current song.

## 🎮 Controls

### GUI Controls
- **Playback Buttons**: Play (▶), Pause (⏸), Stop (⏹), Next (⏭), Previous (⏮)
- **Mode Buttons**: Shuffle (🔀), Repeat (🔁)
- **Progress Bar**: Click and drag to seek within the current song.
- **Volume Slider**: Adjust playback volume.
- **Theme Toggle**: Switch between dark and light modes.
- **Mini Mode**: Toggle compact player window.

### Keyboard Shortcuts
- **Space**: Play/Pause
- **Left Arrow**: Previous song
- **Right Arrow**: Next song

### Context Menus
- Right-click songs in the playlist for options: Play, Add to Queue, Remove.

## 📁 File Structure

```
kaycee/
├── music.py          # Main application file
├── playlist.json     # Auto-generated playlist storage (created on first run)
└── logo.ico          # Application icon (optional)
```

## 🔧 How It Works

1. **Initialization**: Pygame initializes audio, CustomTkinter sets up the themed UI.
2. **Playlist Loading**: Songs are loaded from folders/files, metadata extracted using Mutagen.
3. **Playback**: Pygame handles audio playback with controls for volume, seeking, and modes. The queue system allows sequential playback of added songs, automatically advancing and removing completed tracks.
4. **UI Updates**: Tkinter's event loop manages real-time progress updates and user interactions.
5. **Persistence**: Playlist saved to JSON for continuity across sessions.

## 🐛 Troubleshooting

- **GUI Not Showing**: Ensure you're using `pythonw` on Windows. Install all dependencies.
- **No Audio**: Check audio device settings. Pygame requires a working audio setup.
- **Missing Album Art**: Some MP3 files may not have embedded art; a default emoji is shown.
- **Import Errors**: Verify Python version and package installations.

## 📝 Notes

- The player supports recursive folder scanning for music files.
- Playlist and queue are maintained in memory and saved to disk (queue is session-based).
- Album art uses CTkImage for proper high-DPI scaling.
- Queue automatically advances and removes played songs for seamless playback.
- Error handling prevents crashes from corrupted files or missing metadata.

## 🤝 Contributing

Feel free to fork and enhance! Suggestions for new features or improvements are welcome.

---

Built with ❤️ using Python and modern GUI libraries.