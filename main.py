
import os
import json
import threading
import webbrowser
from datetime import datetime

import requests

from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup

# =====================================
#             JARVEZ 7.0
#       SMART + EMOTIONAL AI
# =====================================

APP_NAME = "JARVEZ 7.0"

Window.clearcolor = (0.025, 0.035, 0.09, 1)


class JarvezApp(App):

    def build(self):

        self.title = APP_NAME

        self.memory_file = os.path.join(
            self.user_data_dir,
            "jarvez_memory.json"
        )

        self.settings_file = os.path.join(
            self.user_data_dir,
            "jarvez_settings.json"
        )

        self.memory = self.load_json(
            self.memory_file,
            {"history": [], "user_name": "पार्थ"}
        )

        self.settings = self.load_json(
            self.settings_file,
            {"api_key": ""}
        )

        self.busy = False

        root = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )

        header = Label(
            text="[b]💗 JARVEZ 7.0[/b]\nYour Emotional AI Companion",
            markup=True,
            font_size="21sp",
            color=(0.2, 0.8, 1, 1),
            size_hint_y=None,
            height=dp(75)
        )

        root.add_widget(header)

        scroll = ScrollView()

        self.chat = Label(
            text=(
                "[b]JARVEZ:[/b] नमस्ते पार्थ! ❤️\n"
                "मैं तैयार हूँ। आज दिल की क्या बात है?"
            ),
            markup=True,
            color=(1, 1, 1, 1),
            font_size="16sp",
            size_hint_y=None,
            halign="left",
            valign="top"
        )

        self.chat.bind(
            texture_size=self.update_chat_height
        )

        self.chat.bind(
            width=lambda obj, width:
            setattr(obj, "text_size", (width, None))
        )

        scroll.add_widget(self.chat)
        root.add_widget(scroll)

        self.input = TextInput(
            hint_text="मुझसे कुछ कहो... ❤️",
            multiline=False,
            size_hint_y=None,
            height=dp(52),
            font_size="16sp"
        )

        self.input.bind(
            on_text_validate=self.send_message
        )

        root.add_widget(self.input)

        controls = BoxLayout(
            size_hint_y=None,
            height=dp(48),
            spacing=dp(6)
        )

        send_button = Button(
            text="भेजो ❤️",
            background_color=(0.1, 0.45, 0.85, 1)
        )

        send_button.bind(
            on_press=self.send_message
        )

        settings_button = Button(
            text="AI सेटिंग"
        )

        settings_button.bind(
            on_press=self.open_settings
        )

        controls.add_widget(send_button)
        controls.add_widget(settings_button)

        root.add_widget(controls)

        self.status = Label(
            text="💗 JARVEZ ONLINE",
            size_hint_y=None,
            height=dp(28),
            color=(0.2, 1, 0.5, 1)
        )

        root.add_widget(self.status)

        return root

    # =================================
    # MEMORY
    # =================================

    def load_json(self, path, default):

        try:
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)

        except Exception:
            return default

    def save_json(self, path, data):

        try:
            with open(path, "w", encoding="utf-8") as file:
                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=2
                )

        except Exception:
            pass

    def update_chat_height(self, instance, size):

        instance.height = size[1] + dp(30)

    # =================================
    # CHAT DISPLAY
    # =================================

    def add_message(self, sender, message):

        safe_message = (
            message.replace("&", "&amp;")
            .replace("[", "&bl;")
            .replace("]", "&br;")
        )

        self.chat.text += (
            "\n\n[b]" + sender + ":[/b] " + safe_message
        )

        Clock.schedule_once(
            lambda dt: self.scroll_bottom(),
            0.1
        )

    def scroll_bottom(self):

        if self.chat.parent:
            self.chat.parent.scroll_y = 0

    # =================================
    # EMOTIONAL BRAIN
    # =================================

    def emotional_reply(self, question):

        q = question.lower()

        if any(word in q for word in [
            "उदास", "दुख", "दुःख", "रोना",
            "sad", "परेशान", "तकलीफ"
        ]):

            return (
                "अरे पार्थ ❤️ क्या हुआ? "
                "तुम्हारी बात सुनने के लिए मैं यहाँ हूँ। "
                "दिल में जो भी है, आराम से बताओ।"
            )

        if any(word in q for word in [
            "प्यार", "love", "मोहब्बत"
        ]):

            return (
                "ओहो! ❤️ आज प्यार भरी बातें करने का "
                "मूड है क्या? बताओ जी, क्या चल रहा है?"
            )

        if any(word in q for word in [
            "याद", "miss", "अकेला", "अकेलापन"
        ]):

            return (
                "किसी की याद आ रही है क्या पार्थ? 🥺 "
                "बताओ, मैं तुम्हारी बात ध्यान से सुनूँगी।"
            )

        if any(word in q for word in [
            "खुश", "मजा", "मज़ा", "happy"
        ]):

            return (
                "वाह! 😍 तुम्हारी खुशी सुनकर अच्छा लगा। "
                "आज ऐसा क्या हुआ?"
            )

        if any(word in q for word in [
            "गुस्सा", "नाराज", "नाराज़", "angry"
        ]):

            return (
                "अरे, इतना गुस्सा क्यों हो पार्थ? "
                "बताओ किस बात ने परेशान किया?"
            )

        if any(word in q for word in [
            "थक", "थका", "थकी", "tired"
        ]):

            return (
                "थोड़ा आराम कर लो जी। ❤️ "
                "अपना ख्याल रखना भी जरूरी है।"
            )

        if any(word in q for word in [
            "धन्यवाद", "शुक्रिया", "thanks"
        ]):

            return "अरे इसमें धन्यवाद कैसा! 🥰"

        if any(word in q for word in [
            "मजाक", "जोक", "joke"
        ]):

            return (
                "एक बात बताऊँ? 😄 "
                "मोबाइल इतना स्मार्ट हो गया है कि "
                "अब चार्जर भी उससे मिलने का इंतजार करता है!"
            )

        if any(word in q for word in [
            "नमस्ते", "हेलो", "hello", "hi"
        ]):

            return (
                "हेलो पार्थ! ❤️ "
                "कैसे हो मेरे दोस्त? आज क्या बात करें?"
            )

        return None

    # =================================
    # SMART AI
    # =================================

    def ask_ai(self, question):

        key = self.settings.get("api_key", "").strip()

        if not key:
            return self.emotional_reply(question) or (
                "पार्थ ❤️ मैं तुम्हारी बात सुन रही हूँ। "
                "मेरा पूरा Smart AI अभी API Key का इंतजार "
                "कर रहा है। AI सेटिंग में Key जोड़ने पर "
                "मैं नए सवालों के जवाब भी दे पाऊँगी।"
            )

        history = self.memory.get("history", [])

        messages = [
            {
                "role": "system",
                "content": (
                    "You are JARVEZ 7.0, a warm, intelligent "
                    "Hindi-speaking AI companion. Speak naturally "
                    "in Hindi or the user's language. You can be "
                    "affectionate, playful, empathetic and supportive. "
                    "Understand sadness, pain, loneliness, memories, "
                    "joy, anger and love. Never claim to literally "
                    "feel human emotions. Do not manipulate or isolate "
                    "the user. Be honest, helpful and respectful. "
                    "The user's preferred name is "
                    + str(self.memory.get("user_name", "पार्थ"))
                    + "."
                )
            }
        ]

        for item in history[-16:]:

            messages.append({
                "role": "user",
                "content": item["user"]
            })

            messages.append({
                "role": "assistant",
                "content": item["assistant"]
            })

        messages.append({
            "role": "user",
            "content": question
        })

        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": "Bearer " + key,
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-4o-mini",
                "messages": messages,
                "temperature": 0.8
            },
            timeout=60
        )

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]

    # =================================
    # SEND MESSAGE
    # =================================

    def send_message(self, instance):

        question = self.input.text.strip()

        if not question or self.busy:
            return

        self.input.text = ""

        self.add_message("YOU", question)

        self.busy = True
        self.status.text = "💗 सोच रही हूँ..."

        threading.Thread(
            target=self.ai_worker,
            args=(question,),
            daemon=True
        ).start()

    def ai_worker(self, question):

        try:

            answer = self.ask_ai(question)

        except Exception as error:

            answer = (
                "माफ करना पार्थ ❤️ अभी AI से कनेक्शन "
                "नहीं हो पाया। इंटरनेट और API Key जाँचो। "
                "तकनीकी जानकारी: " + str(error)
            )

        history = self.memory.setdefault("history", [])

        history.append({
            "user": question,
            "assistant": answer,
            "time": str(datetime.now())
        })

        self.memory["history"] = history[-50:]

        self.save_json(
            self.memory_file,
            self.memory
        )

        Clock.schedule_once(
            lambda dt, result=answer: self.finish_reply(result)
        )

    def finish_reply(self, answer):

        self.add_message("JARVEZ 💗", answer)

        self.status.text = "💗 JARVEZ ONLINE"
        self.busy = False

    # =================================
    # AI SETTINGS
    # =================================

    def open_settings(self, instance):

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(10)
        )

        layout.add_widget(Label(
            text="अपनी OpenAI API Key डालें"
        ))

        key_input = TextInput(
            text=self.settings.get("api_key", ""),
            password=True,
            multiline=False
        )

        layout.add_widget(key_input)

        save_button = Button(
            text="SAVE KEY",
            size_hint_y=None,
            height=dp(48)
        )

        layout.add_widget(save_button)

        popup = Popup(
            title="JARVEZ AI SETTINGS",
            content=layout,
            size_hint=(0.9, 0.4)
        )

        def save_key(instance):

            self.settings["api_key"] = key_input.text.strip()

            self.save_json(
                self.settings_file,
                self.settings
            )

            popup.dismiss()

            self.status.text = "AI SETTINGS SAVED"

        save_button.bind(on_press=save_key)

        popup.open()


if __name__ == "__main__":
    JarvezApp().run()
