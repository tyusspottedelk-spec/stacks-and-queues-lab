import random

class Queue:
    """A FIFO queue for customer entries."""

    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the front item, or None if the queue is empty."""
        if self.is_empty():
            return None
        return self.items.pop(0)

    def peek(self):
        """Return the front item without removing it, or None if empty."""
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        """Return whether the queue contains no items."""
        return len(self.items) == 0

    def select_and_announce_winner(self):
        """
        Randomly selects a winner from the queue.
        Dequeues all items up to and including the winner.
        Returns the name of the winning customer.
        """
        if self.is_empty():
            return None

        winner_index = random.randrange(len(self.items))
        winner = None
        for _ in range(winner_index + 1):
            winner = self.dequeue()
        return winner
