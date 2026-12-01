"""Node class for the doubly linked list of songs."""


class Node:
    """One link in a playlist: a song plus links to the previous and next nodes."""

    def __init__(self, song):
        self.song = song
        self.prev = None
        self.next = None