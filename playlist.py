"""Playlist class: songs stored in a doubly linked list."""
import random

from node import Node


class Playlist:
    """A named playlist whose songs are kept in a doubly linked list."""

    def __init__(self, name):
        self.name = name
        self.head = None
        self.tail = None

    @property
    def songs(self):
        """Return the songs as a normal list, by walking the linked list."""
        out, node = [], self.head
        while node:
            out.append(node.song)
            node = node.next
        return out

    def find_node(self, name):
        """Return the node holding this song name (blank = first node) or None."""
        if not name:
            return self.head
        node = self.head
        while node and node.song.name.lower() != name.lower():
            node = node.next
        return node

    def find(self, name):
        """Return the song with this name or None."""
        node = self.find_node(name) if name else None
        return node.song if node else None

    def add(self, song):
        """Append a song at the tail of the list."""
        node = Node(song)
        if self.tail:
            self.tail.next, node.prev = node, self.tail
            self.tail = node
        else:
            self.head = self.tail = node

    def remove(self, name):
        """Unlink a song by name. Returns True if it existed."""
        node = self.find_node(name) if name else None
        if not node:
            return False
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        return True

    def change(self, old_name, name, singer, genre):
        """Update song details; blank values keep the old value."""
        song = self.find(old_name)
        if not song:
            return False
        song.name, song.singer, song.genre = name or song.name, singer or song.singer, genre or song.genre
        return True

    def _rebuild(self, songs):
        """Relink the list from a Python list of songs."""
        self.head = self.tail = None
        for song in songs:
            self.add(song)

    def sort(self):
        """Sort songs by name, ascending."""
        self._rebuild(sorted(self.songs, key=lambda s: s.name.lower()))

    def shuffle(self):
        """Randomly reorder songs."""
        songs = self.songs
        random.shuffle(songs)
        self._rebuild(songs)

    def __str__(self):
        return f"{self.name}: " + " ; ".join(str(s) for s in self.songs)