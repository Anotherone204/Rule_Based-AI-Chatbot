"""
==========================================================
Rule-Based AI Chatbot
UI Module
==========================================================
Author : Mahwish Abid
Description:
Professional GUI using CustomTkinter
==========================================================
"""
from chatbot import ChatBot
import customtkinter as ctk
from theme import *
from PIL import Image
from storage import ConversationStorage
import tkinter.messagebox as msg

class ChatbotUI:

    def __init__(self):

        # -------------------------------
        # Appearance
        # -------------------------------

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # -------------------------------
        # Main Window
        # -------------------------------

        self.root = ctk.CTk()
        try:
            self.root.iconbitmap("assets/logo.ico")
        except Exception as e:
            print("Icon could not be loaded:", e)
        self.root.title("AI Assistant")

        self.root.geometry("1400x850")

        self.root.minsize(1100, 700)

        self.root.configure(fg_color=BACKGROUND)
        self.chatbot = ChatBot()
        self.storage = ConversationStorage()

        self.current_messages = []

        self.current_chat_title = "New Chat"
        self.logo_image = None
       

        try:
            self.logo_image = ctk.CTkImage(
                light_image=Image.open("assets/logo_image.png"),
                dark_image=Image.open("assets/logo_image.png"),
                size=(42, 42)
            )
        except Exception as e:
            print("Logo could not be loaded:", e)

                # Build UI

        self.create_layout()

        self.create_header()

        self.create_sidebar()

        self.create_chat_area()

        self.create_footer()
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.on_close
        )

    # ======================================================
    # Layout
    # ======================================================

    def create_layout(self):

        # ---------------- Header ----------------

        self.header = ctk.CTkFrame(
        self.root,
        height=55,
        fg_color=HEADER,
        corner_radius=0
         )
        self.header.pack(fill="x")
        ctk.CTkFrame(
        self.header,
        height=1,
        fg_color=DIVIDER).pack(side="bottom", fill="x")

        # ---------------- Body ----------------

        self.body = ctk.CTkFrame(
            self.root,
            fg_color=BACKGROUND
        )

        self.body.pack(
            fill="both",
            expand=True
        )

        # ---------------- Sidebar ----------------

        self.sidebar = ctk.CTkFrame(
            self.body,
            width=260,
            fg_color=SIDEBAR,
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        # ---------------- Chat Area ----------------

        self.chat_area = ctk.CTkFrame(
            self.body,
            fg_color=CHAT_BACKGROUND
        )

        self.chat_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        # ---------------- Footer ----------------

        self.footer = ctk.CTkFrame(
            self.root,
            height=90,
            fg_color=FOOTER,
            corner_radius=0
        )

        self.footer.pack(fill="x")

    # ======================================================
    # Header
    # ======================================================

    def create_header(self):
        if self.logo_image:
            logo = ctk.CTkLabel(
                self.header,
                image=self.logo_image,
                text=""
            )
        else:
            logo = ctk.CTkLabel(
                self.header,
                text="🤖",
                font=("Segoe UI Emoji", 28)
            )

        logo.pack(
            side="left",
            padx=(20, 8)
        )

        # Title
        title = ctk.CTkLabel(
            self.header,
            text="AI Assistant",
            font=TITLE_FONT,
            text_color=TEXT
        )

        title.pack(side="left")
        subtitle = ctk.CTkLabel(
        self.header,
            text="Rule-Based AI Chatbot",
            font=("Segoe UI", 13),
            text_color=LIGHT_TEXT
        )

        subtitle.pack(
            side="left",
            padx=(10,0)
        )

        # Status
        status = ctk.CTkLabel(
            self.header,
            text="● Online",
            text_color=ONLINE,
            font=NORMAL_FONT
        )

        status.pack(
            side="right",
            padx=25
        )
    # ======================================================
    # Sidebar
    # ======================================================

    def create_sidebar(self):

    # ================= Logo =================

        if self.logo_image:

            logo = ctk.CTkLabel(
                self.sidebar,
                image=self.logo_image,
                text=""
            )

        else:

            logo = ctk.CTkLabel(
                self.sidebar,
                text="🤖",
                font=("Segoe UI Emoji", 48)
            )

        logo.pack(pady=(20, 5))

        # ================= App Name =================

        title = ctk.CTkLabel(
            self.sidebar,
            text="AI Assistant",
            font=HEADING_FONT,
            text_color=TEXT
        )

        title.pack(pady=(0, 20))

        # ================= New Chat =================

        self.new_chat_btn = self.create_sidebar_button(
            "➕  New Chat",
            self.new_chat
        )

        # ================= Divider =================

        divider = ctk.CTkFrame(
            self.sidebar,
            height=1,
            fg_color=DIVIDER
        )

        divider.pack(fill="x", padx=15, pady=15)

        # ================= History =================

        history_title = ctk.CTkLabel(
            self.sidebar,
            text="History",
            font=NORMAL_FONT,
            text_color=LIGHT_TEXT,
            anchor="w"
        )

        history_title.pack(fill="x", padx=20)

        self.history_frame = ctk.CTkScrollableFrame(
            self.sidebar,
            fg_color="transparent",
            corner_radius=0
        )

        self.history_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(10, 10)
        )

        self.empty_history = ctk.CTkLabel(
            self.history_frame,
            text="No conversations yet",
            text_color=LIGHT_TEXT
        )

        self.empty_history.pack(pady=15)

        # ================= Divider =================

        divider2 = ctk.CTkFrame(
            self.sidebar,
            height=1,
            fg_color=DIVIDER
        )

        divider2.pack(fill="x", padx=15, pady=10)

        # ================= Bottom Buttons =================

        self.help_btn = self.create_sidebar_button(
            "❓  Help",
            self.show_help
        )

        self.about_btn = self.create_sidebar_button(
            "ℹ️  About",
            self.show_about
        )
        self.delete_btn = self.create_sidebar_button(

            "🗑 Delete History",

            self.delete_history

        )
        self.refresh_history()
    # ======================================================
    # Sidebar Button
    # ======================================================

    def create_sidebar_button(self, text, command):

        button = ctk.CTkButton(
            self.sidebar,
            text=text,
            command=command,
            height=52,
            corner_radius=10,
            fg_color="transparent",
            hover_color="#2F2F2F",
            text_color=TEXT,
            anchor="w",
            font=NORMAL_FONT
        )

        button.pack(
            fill="x",
            padx=15,
            pady=5
        )

        return button

    # ======================================================
    # Chat Area
    # ======================================================

    def create_chat_area(self):

        # Main container

        self.chat_container = ctk.CTkFrame(
            self.chat_area,
            fg_color=CHAT_BACKGROUND
        )

        self.chat_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(20,10)
        )

        # Scrollable Chat

        self.chat_scroll = ctk.CTkScrollableFrame(
            self.chat_container,
            fg_color=CHAT_BACKGROUND,
            corner_radius=0
        )

        self.chat_scroll.pack(
            fill="both",
            expand=True
        )

        # Welcome Message

        self.add_bot_message(
            "👋 Welcome!\n\n"
            "I'm your Rule-Based AI Assistant.\n\n"
            "Ask me anything or type 'help' to see available commands."
        )
    

    def create_footer(self):

        # Main Footer Container
        self.footer_container = ctk.CTkFrame(
            self.footer,
            fg_color=FOOTER,
            corner_radius=0
        )

        self.footer_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        # Message Entry
        self.message_entry = ctk.CTkEntry(
            self.footer_container,
            placeholder_text="Type your message here...",
            height=52,
            font=NORMAL_FONT,
            fg_color=ENTRY,
            border_width=0,
            text_color=TEXT
        )

        self.message_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        # Press Enter to Send
        self.message_entry.bind("<Return>", self.send_message)

        # Clear Button
        self.clear_button = ctk.CTkButton(
        self.footer_container,
        text="✕",
        font=("Segoe UI Symbol", 18, "bold"),
        width=50,
        height=52,
        fg_color="#444444",
        hover_color="#555555",
        command=self.clear_input
        )

        self.clear_button.pack(
            side="right",
            padx=(10, 0)
        )

        # Send Button
        self.send_button = ctk.CTkButton(
        self.footer_container,
        text="➜",
        font=("Segoe UI Symbol", 20, "bold"),
        width=50,
        height=52,
        fg_color=BUTTON,
        hover_color=BUTTON_HOVER,
        command=self.send_message
         )

        self.send_button.pack(
            side="right"
        )
        self.message_entry.focus()
    def add_bot_message(self, message):

        row = ctk.CTkFrame(
            self.chat_scroll,
            fg_color="transparent"
        )
        row.pack(
            fill="x",
            padx=120,
            pady=8
        )
        bubble = ctk.CTkFrame(
            row,
            fg_color=BOT_BUBBLE,
            corner_radius=15
        )

        bubble.pack(
            side="left",
            anchor="w"
        )

        label = ctk.CTkLabel(
            bubble,
            text=message,
            justify="left",
            wraplength=700,
            text_color=TEXT,
            font=CHAT_FONT
        )

        label.pack(
            padx=15,
            pady=12
        )

        self.scroll_bottom()
       
    # ======================================================
# Typing Indicator
# ======================================================

    def show_typing(self):

        row = ctk.CTkFrame(
            self.chat_scroll,
            fg_color="transparent"
        )

        row.pack(fill="x", pady=8, padx=120)

        bubble = ctk.CTkFrame(
            row,
            fg_color=BOT_BUBBLE,
            corner_radius=15
        )

        bubble.pack(side="left", anchor="w")

        label = ctk.CTkLabel(
            bubble,
            text="🤖 AI Assistant\n\nTyping...",
            justify="left",
            text_color=TEXT,
            font=CHAT_FONT
        )

        label.pack(padx=15, pady=12)

        self.scroll_bottom()

        return row
    def scroll_bottom(self):

            self.root.after(
                50,
                lambda: self.chat_scroll._parent_canvas.yview_moveto(1.0)
            )
    # ======================================================
    def add_user_message(self, message):

        row = ctk.CTkFrame(
            self.chat_scroll,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=120,
            pady=8
        )
        bubble = ctk.CTkFrame(
            row,
            fg_color=USER_BUBBLE,
            corner_radius=18
        )

        bubble.pack(
            side="right",
            anchor="e"
        )

        label = ctk.CTkLabel(
            bubble,
            text=message,
            justify="left",
            wraplength=700,
            text_color="white",
            font=CHAT_FONT
        )

        label.pack(
            padx=18,
            pady=14
        )
        self.scroll_bottom()
        
           
    # ======================================================
    # Send Message
    # ======================================================
    def send_message(self, event=None):

        message = self.message_entry.get().strip()

        if not message:
            return

        self.add_user_message(message)

        self.message_entry.delete(0, "end")

        response = self.chatbot.get_response(message)

        typing_widget = self.show_typing()
        self.send_button.configure(state="disabled")
        self.message_entry.configure(state="disabled")

        self.root.after(
            900,
            lambda: self.finish_bot_reply(
                typing_widget,
                response
            )
        )
        # Save current conversation in memory

        self.current_messages.append({

            "user": message,

            "bot": response

            })

        # First user message becomes title

        if len(self.current_messages) == 1:

            if len(message) > 30:
                self.current_chat_title = message[:30] + "..."
            else:
                self.current_chat_title = message

            self.refresh_history()
        self.message_entry.focus()
    # ======================================================
# Finish Bot Reply
# ======================================================

    def finish_bot_reply(self, typing_widget, response):

            typing_widget.destroy()
            self.send_button.configure(state="normal")
            self.message_entry.configure(state="normal")

            self.add_bot_message(response)

            self.message_entry.focus()
    
        # ======================================================
        # Clear Chat
        # ======================================================

    def clear_messages(self):

        for widget in self.chat_scroll.winfo_children():
            widget.destroy()
    def clear_chat(self):

        self.clear_messages()

        self.add_bot_message(
            "👋 Welcome!\n\n"
            "I'm your Rule-Based AI Assistant.\n\n"
            "How can I help you today?"
        )
    def clear_input(self):

        self.message_entry.delete(0, "end")

        self.message_entry.focus()
    def new_chat(self):

            # Save previous conversation
            if self.current_messages:
                self.save_current_chat()

            # Clear screen
            self.clear_chat()

            # Reset current conversation
            self.current_messages = []
            self.scroll_bottom()

            self.current_chat_title = "New Chat"

            self.message_entry.delete(0, "end")

            self.message_entry.focus()


    def show_help(self):

        self.add_bot_message(
            self.chatbot.help_response()
        )


    def show_about(self):

        self.add_bot_message(
            self.chatbot.about_response()
        )
    def delete_history(self):

            answer = msg.askyesno(
                "Delete",
                "Delete all conversations?"
            )

            if not answer:
                return

            self.storage.clear_history()

            self.refresh_history()

            self.clear_chat()
    def refresh_history(self):

        for widget in self.history_frame.winfo_children():
            widget.destroy()

        history = self.storage.load_history()

        if not history:

            self.empty_history = ctk.CTkLabel(
                self.history_frame,
                text="No conversations yet",
                text_color=LIGHT_TEXT
            )

            self.empty_history.pack(pady=15)
            return

        for index, chat in enumerate(history):

            title = chat["title"]

            if len(title) > 28:
                    title = title[:28] + "..."

            btn = ctk.CTkButton(
                    self.history_frame,
                    text="💬 " + title,
                    fg_color="transparent",
                    hover_color="#2B2B2B",
                    anchor="w",
                    command=lambda i=index: self.load_chat(i)
                )

            btn.pack(fill="x", pady=3)
    def load_chat(self, index):

        history = self.storage.load_history()

        chat = history[index]

        self.clear_chat()

        self.current_messages = chat["messages"]

        self.current_chat_title = chat["title"]

        for item in chat["messages"]:
            self.add_user_message(item["user"])
            self.add_bot_message(item["bot"])
        self.scroll_bottom()
    def save_current_chat(self):

            if not self.current_messages:
                return

            self.storage.add_conversation(
                self.current_chat_title,
                self.current_messages
            )

            self.current_messages = []
            self.current_chat_title = "New Chat"

            self.refresh_history()
    def on_close(self):

            if self.current_messages:
                self.save_current_chat()

            self.root.destroy()
    def run(self):

            self.root.mainloop()