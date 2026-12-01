"""Player class: play, pause, resume, next, previous, stop."""
import os

try:
    import pygame  # audio engine (pip install pygame-ce)
except ImportError:
    pygame = None


class Player:
    """Plays songs from a playlist's linked list and moves along it."""

    def __init__(self):
        self.current = None  # the Node being played (None when stopped)
        self.paused = False

    def _audio_on(self):
        """True if the audio engine is running."""
        return pygame is not None and pygame.mixer.get_init() is not None

    def start(self, playlist, song_name):
        """Start playing from the named song (blank = first). False if not found."""
        node = playlist.find_node(song_name)
        if node:
            self._play(node)
        return node is not None

    def _play(self, node):
        """Load and play the audio file of one node."""
        self.current, self.paused = node, False
        song = node.song
        print(f"Now playing: {song.name} by {song.singer} [{song.genre}]")
        if not song.path:
            print("(no audio file for this song)")
        elif not os.path.isfile(song.path):
            print(f"Audio file not found: {song.path}")
        elif pygame is None:
            print("pygame is not installed. Run: pip install pygame-ce")
        else:
            try:
                pygame.mixer.init()
                pygame.mixer.music.load(song.path)
                pygame.mixer.music.play()
            except pygame.error as err:
                print(f"Could not play audio: {err}")

    def pause(self):
        """Pause the current song."""
        if self._audio_on():
            pygame.mixer.music.pause()
        self.paused = True
        print("Paused.")

    def resume(self):
        """Continue a paused song."""
        if self._audio_on():
            pygame.mixer.music.unpause()
        self.paused = False
        print("Resumed.")

    def next(self):
        """Play the next song in the linked list."""
        if self.current.next:
            self._play(self.current.next)
        else:
            print("End of playlist.")

    def previous(self):
        """Play the previous song in the linked list."""
        if self.current.prev:
            self._play(self.current.prev)
        else:
            print("Start of playlist.")

    def stop(self):
        """Stop playback completely."""
        if self._audio_on():
            pygame.mixer.music.stop()
        self.current, self.paused = None, False
        print("Stopped.")