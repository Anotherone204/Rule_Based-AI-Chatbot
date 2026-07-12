"""
==========================================================
Rule-Based AI Chatbot
Chatbot Engine
==========================================================
Author : Mahwish Abid
Description:
Rule-Based Chatbot Engine
==========================================================
"""

from datetime import datetime


class ChatBot:

    def __init__(self):

        # ---------------- Greetings ----------------

        self.greetings = [
            "hello",
            "hi",
            "hey",
            "good morning",
            "good afternoon",
            "good evening",
            "assalamualaikum",
            "salam"
        ]

        # ---------------- Help ----------------

        self.help_keywords = [
            "help",
            "command",
            "commands",
            "menu"
        ]

        # ---------------- About ----------------

        self.about_keywords = [
            "about",
            "who are you",
            "your name",
            "how are you",
            "what is your purpose",
            "what can you do",
            "about yourself"
        ]

        # ---------------- AI ----------------

        self.ai_keywords = [
            "ai",
            "artificial intelligence"
        ]

        # ---------------- Python ----------------

        self.python_keywords = [
            "python",
            "guido",
            "programming language"
        ]

        # ---------------- Time ----------------

        self.time_keywords = [
            "time",
            "clock",
            "current time"
        ]

        # ---------------- Date ----------------

        self.date_keywords = [
            "date",
            "today",
            "current date"
        ]

        # ---------------- Exit ----------------

        self.exit_keywords = [
            "bye",
            "goodbye",
            "exit",
            "quit",
            "ok bye"
        ]

    # ==================================================

    def normalize(self, message):

        return message.lower().strip()

    # ==================================================

    def contains_keyword(self, message, keywords):

        for keyword in keywords:

            if keyword in message:
                return True

        return False

    # ==================================================

    def get_response(self, message):

        message = self.normalize(message)

        if self.contains_keyword(message, self.greetings):
            return self.greeting_response()

        elif self.contains_keyword(message, self.help_keywords):
            return self.help_response()

        elif self.contains_keyword(message, self.about_keywords):
            return self.about_response()

        elif self.contains_keyword(message, self.ai_keywords):
            return self.ai_response()

        elif self.contains_keyword(message, self.python_keywords):
            return self.python_response()

        elif self.contains_keyword(message, self.time_keywords):
            return self.time_response()

        elif self.contains_keyword(message, self.date_keywords):
            return self.date_response()

        elif self.contains_keyword(message, self.exit_keywords):
            return self.exit_response()

        else:
            return self.default_response()

    # ==================================================

    def greeting_response(self):

        return (
            "Hello! 👋\n\n"
            "Welcome to the Rule-Based AI Assistant.\n\n"
            "How can I help you today?"
        )

    # ==================================================

    def help_response(self):

        return (
            "I can help you with:\n\n"
            "• Greetings\n"
            "• About Me\n"
            "• Artificial Intelligence\n"
            "• Python\n"
            "• Current Date\n"
            "• Current Time\n\n"
            "Try asking:\n"
            "• What is AI?\n"
            "• Tell me about Python\n"
            "• What is today's date?\n"
            "• What time is it?"
        )

    # ==================================================

    def about_response(self):

        return (
            "I am a Rule-Based AI Assistant developed using Python "
            "and CustomTkinter.\n\n"
            "I answer user questions using predefined rules and keyword matching."
        )

    # ==================================================

    def ai_response(self):

        return (
            "Artificial Intelligence (AI) is the simulation of "
            "human intelligence by computers.\n\n"
            "AI enables machines to learn, reason, solve problems, "
            "and make decisions."
        )

    # ==================================================

    def python_response(self):

        return (
            "Python is a high-level, interpreted programming language.\n\n"
            "It was created by Guido van Rossum and released in 1991.\n\n"
            "Python is widely used in Web Development, AI, Data Science, "
            "Automation, and Cyber Security."
        )

    # ==================================================

    def time_response(self):

        return datetime.now().strftime(
            "Current Time\n\n%I:%M:%S %p"
        )

    # ==================================================

    def date_response(self):

        return datetime.now().strftime(
            "Today's Date\n\n%d %B %Y"
        )

    # ==================================================

    def exit_response(self):

        return (
            "Thank you for using the Rule-Based AI Assistant.\n\n"
            "Have a wonderful day! 👋"
        )

    # ==================================================

    def default_response(self):

        return (
            "I'm sorry, I couldn't understand your request.\n\n"
            "Type 'help' to see what I can do."
        )