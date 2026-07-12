"""
==========================================================
Conversation Storage
==========================================================
"""

import json
import os


class ConversationStorage:

    FILE_NAME = "history.json"

    def __init__(self):

        if not os.path.exists(self.FILE_NAME):

            with open(self.FILE_NAME, "w") as file:
                json.dump([], file)

    # ----------------------------------------

    def load_history(self):

        with open(self.FILE_NAME, "r") as file:
            return json.load(file)

    # ----------------------------------------

    def save_history(self, history):

        with open(self.FILE_NAME, "w") as file:
            json.dump(history, file, indent=4)

    # ----------------------------------------

    def add_conversation(self, title, messages):

        history = self.load_history()

        history.append({

            "title": title,

            "messages": messages

        })

        self.save_history(history)

    # ----------------------------------------

    def clear_history(self):

        self.save_history([])