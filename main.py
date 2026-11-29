from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.core.window import Window
import requests, threading

API_URL = "https://api.notrack.ai/v1/chat/completions"
API_KEY = "DCRN0-94VZ4-K8W37-KG34J-P40PF"
MODEL = "notrack-uncensored"

Window.clearcolor = (0.05, 0.05, 0.08, 1)

class RcApp(App):
    def build(self):
        self.title = "Rc"
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        self.scroll = ScrollView()
        self.chat_log = Label(size_hint_y=None, halign='left', valign='top', color=(0.8, 0.9, 0.8, 1), text="[color=00ffcc]System:[/color] Connection ready.\n")
        self.chat_log.bind(texture_size=self.chat_log.setter('size'))
        self.scroll.add_widget(self.chat_log)
        layout.add_widget(self.scroll)
        
        input_layout = BoxLayout(size_hint_y=None, height=50, spacing=5)
        self.input_field = TextInput(hint_text="Type message...", multiline=False, background_color=(0.1,0.1,0.15,1), foreground_color=(0.9,0.9,0.9,1))
        send_btn = Button(text="SEND", size_hint_x=None, width=80, background_color=(0.0, 0.6, 0.5, 1))
        send_btn.bind(on_press=self.send_message)
        input_layout.add_widget(self.input_field)
        input_layout.add_widget(send_btn)
        layout.add_widget(input_layout)
        
        return layout

    def send_message(self, instance):
        user_text = self.input_field.text.strip()
        if not user_text: return
        self.input_field.text = ""
        self.append_chat(f"[color=00ffcc]You:[/color] {user_text}\n")
        threading.Thread(target=self.call_api, args=(user_text,)).start()

    def append_chat(self, text):
        self.chat_log.text += text + "\n"
        self.scroll.scroll_y = 0

    def call_api(self, text):
        headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
        payload = {"model": MODEL, "messages": [{"role": "user", "content": text}]}
        try:
            r = requests.post(API_URL, json=payload, headers=headers, timeout=30)
            if r.status_code == 200:
                reply = r.json()['choices'][0]['message']['content']
                self.append_chat(f"[color=ffaa00]Rc:[/color] {reply}\n")
            else:
                self.append_chat(f"[color=ff0000]Error:[/color] {r.status_code}\n")
        except Exception as e:
            self.append_chat(f"[color=ff0000]Error:[/color] {str(e)}\n")

if __name__ == "__main__":
    RcApp().run()
