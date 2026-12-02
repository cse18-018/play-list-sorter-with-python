# Music Playlist Sorter

A small console-based music playlist manager written in Python. It uses classes, a doubly linked list for the songs in each playlist, and plays real audio files.

## Requirements
- Python 3.10 or newer
- `pygame-ce` for audio playback (`pip install -r requirements.txt`)

Audio only plays when the program runs on a computer with speakers. In GitHub Codespaces the menu works, but there is no sound device.

## How to run
```
pip install -r requirements.txt
python main.py
```
Login (3 attempts, then a 5-minute lock message):
- Username: `user123`
- Password: `Givemetheykey123`

## Run the tests
```
python -m unittest -v
```
The tests cover authentication, lock-out, add/remove song, change song, rename/remove playlist, duplicates, sorting, shuffle, export/load, the linked list and the player controls.

## Menu options
| Option | Task |
|---|---|
| 1 | Add song to a playlist (creates the playlist if new) |
| 2 | Change song details (name, singer, genre) |
| 3 | Rename a playlist |
| 4 | Remove a playlist and all its songs |
| 5 | Remove a song from a playlist |
| 6 | Show duplicated songs and the playlists containing them |
| 7 | Sort playlists by name (ascending) |
| 8 | Sort songs in each playlist by name (ascending) |
| 9 | Shuffle songs in each playlist |
| 10 | Export playlists to a text file |
| 11 | Play music: controls `p` pause, `r` resume, `n` next, `b` back, `s` stop |
| 12 | Show all playlists |
| 13 | Load playlists from a file |
| 14 | Import a folder of audio files into a playlist (e.g. `music/rock`) |
| 0 | Exit |

## Playlist file format
One playlist per line. Songs are separated by `;` and fields by `|`. The audio path is optional.
```
Rock: Africa | Toto | Rock | music/rock/africa.mp3 ; Thunder | AC/DC | Rock
Chill: Sunset | Sam | Pop
```
Avoid `:`, `;` and `|` inside names.

## Project structure
```
main.py                 entry point: login, then menu
song.py                 Song
node.py                 Node (linked list link)
playlist.py             Playlist (doubly linked list of songs)
library.py              Library (all playlists, duplicates, load, export, folder import)
authenticator.py        Authenticator (login and attempt limit)
player.py               Player (play, pause, resume, next, previous, stop)
menu.py                 Menu (console interface)
test_playlist_app.py    automated tests
music/                  sample audio files (rock, rnb, country)
```

## Known limitations
- Playlists are kept in memory only; use option 10 to save and option 13 to load.
- The next song does not start automatically when one finishes; press `n`.
- The 5-minute lock is a message only, as allowed by the brief.
- Duplicates are matched by song name and singer (case-insensitive).
