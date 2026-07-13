import math
import threading
import tkinter as tk
from ui.settings import SettingsWindow
from datetime import datetime

import customtkinter as ctk

from brain.agent import agent
from speech.listen import listen
from speech.speak import speak


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class JaxApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()

        self.title("JAX AI")
        self.geometry("1180x760")
        self.minsize(960, 650)

        self.configure(fg_color="#03070B")

        self.is_busy = False
        self.current_status = "ONLINE"
        self.animation_angle = 0
        self.voice_enabled = True
        self.always_on_top = False
        self.voice_enabled = True
        self.always_on_top = False
        self.settings_window = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()

        self.add_message(
            "JAX",
            "Sistemler aktif. Komutlarınızı bekliyorum."
        )

        self.update_clock()
        self.animate_core()
        self.message_entry.focus()

    # =========================================================
    # SIDEBAR
    # =========================================================

    def create_sidebar(self) -> None:
        sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color="#071018",
            border_width=0
        )
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        logo = ctk.CTkLabel(
            sidebar,
            text="JAX",
            font=ctk.CTkFont(size=42, weight="bold"),
            text_color="#4DD8FF"
        )
        logo.pack(pady=(35, 0))

        subtitle = ctk.CTkLabel(
            sidebar,
            text="INTELLIGENCE SYSTEM",
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color="#55798B"
        )
        subtitle.pack(pady=(0, 35))

        self.create_sidebar_button(sidebar, "◉", "Ana Sistem")
        self.create_sidebar_button(sidebar, "⌁", "Yetenekler")
        self.create_sidebar_button(sidebar, "▦", "Hafıza")
        self.create_sidebar_button(
            sidebar,
            "⚙",
            "Ayarlar",
            command=self.open_settings
     )

        separator = ctk.CTkFrame(
            sidebar,
            height=1,
            fg_color="#153140"
        )
        separator.pack(fill="x", padx=24, pady=28)

        system_title = ctk.CTkLabel(
            sidebar,
            text="SİSTEM DURUMU",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="#55798B"
        )
        system_title.pack(anchor="w", padx=28)

        self.sidebar_status = ctk.CTkLabel(
            sidebar,
            text="● TÜM SİSTEMLER AKTİF",
            font=ctk.CTkFont(size=11),
            text_color="#35E58A"
        )
        self.sidebar_status.pack(
            anchor="w",
            padx=28,
            pady=(10, 0)
        )

        self.clock_label = ctk.CTkLabel(
            sidebar,
            text="--:--",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#A9DFF2"
        )
        self.clock_label.pack(side="bottom", pady=(0, 10))

        version = ctk.CTkLabel(
            sidebar,
            text="JAX CORE v0.9",
            font=ctk.CTkFont(size=10),
            text_color="#345160"
        )
        version.pack(side="bottom", pady=(0, 8))

    def create_sidebar_button(
        self,
        parent,
        icon: str,
        text: str,
        command=None
    ) -> None:
     button = ctk.CTkButton(
         parent,
         text=f"{icon}   {text}",
         anchor="w",
         height=44,
         corner_radius=8,
         fg_color="transparent",
         hover_color="#102734",
         text_color="#B5CDD8",
         font=ctk.CTkFont(size=14),
         command=command
     )
     button.pack(fill="x", padx=18, pady=4)

    # =========================================================
    # MAIN AREA
    # =========================================================

    def create_main_area(self) -> None:
        self.main_area = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#03070B"
        )
        self.main_area.grid(row=0, column=1, sticky="nsew")

        self.main_area.grid_columnconfigure(0, weight=1)
        self.main_area.grid_rowconfigure(2, weight=1)

        self.create_topbar()
        self.create_core_section()
        self.create_chat_section()
        self.create_input_section()

    def create_topbar(self) -> None:
        topbar = ctk.CTkFrame(
            self.main_area,
            height=64,
            corner_radius=0,
            fg_color="#071018"
        )
        topbar.grid(row=0, column=0, sticky="ew")
        topbar.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            topbar,
            text="JAX COMMAND INTERFACE",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#8EB5C6"
        )
        title.grid(
            row=0,
            column=0,
            padx=25,
            pady=20,
            sticky="w"
        )

        self.top_status = ctk.CTkLabel(
            topbar,
            text="● ONLINE",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#35E58A"
        )
        self.top_status.grid(
            row=0,
            column=1,
            padx=25,
            sticky="e"
        )

    # =========================================================
    # ANIMATED CORE
    # =========================================================

    def create_core_section(self) -> None:
        core_frame = ctk.CTkFrame(
            self.main_area,
            height=245,
            corner_radius=0,
            fg_color="#03070B"
        )
        core_frame.grid(row=1, column=0, sticky="ew")
        core_frame.grid_columnconfigure(0, weight=1)

        self.core_canvas = tk.Canvas(
            core_frame,
            width=260,
            height=205,
            bg="#03070B",
            highlightthickness=0
        )
        self.core_canvas.grid(row=0, column=0, pady=(10, 0))

        self.status_label = ctk.CTkLabel(
            core_frame,
            text="SİSTEM HAZIR",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#4DD8FF"
        )
        self.status_label.grid(row=1, column=0, pady=(0, 14))

    def animate_core(self) -> None:
        self.core_canvas.delete("all")

        center_x = 130
        center_y = 102

        colors = {
            "ONLINE": "#1889B8",
            "LISTENING": "#35E58A",
            "THINKING": "#A86BFF",
            "SPEAKING": "#4DD8FF",
            "ERROR": "#FF5B6E"
        }

        speeds = {
            "ONLINE": 2,
            "LISTENING": 8,
            "THINKING": 5,
            "SPEAKING": 10,
            "ERROR": 1
        }

        color = colors.get(self.current_status, "#1889B8")
        speed = speeds.get(self.current_status, 2)

        for index in range(4):
            radius = 55 + (index * 14)
            start_angle = self.animation_angle + (index * 55)

            self.core_canvas.create_arc(
                center_x - radius,
                center_y - radius,
                center_x + radius,
                center_y + radius,
                start=start_angle,
                extent=195,
                style="arc",
                outline=color,
                width=2
            )

        pulse = 5 * math.sin(
            math.radians(self.animation_angle * 3)
        )

        inner_radius = 38 + pulse

        self.core_canvas.create_oval(
            center_x - inner_radius,
            center_y - inner_radius,
            center_x + inner_radius,
            center_y + inner_radius,
            outline=color,
            width=3
        )

        self.core_canvas.create_oval(
            center_x - 24,
            center_y - 24,
            center_x + 24,
            center_y + 24,
            fill="#071923",
            outline="#7CE4FF",
            width=2
        )

        self.core_canvas.create_text(
            center_x,
            center_y,
            text="JAX",
            fill="#D1F5FF",
            font=("Segoe UI", 14, "bold")
        )

        self.animation_angle = (
            self.animation_angle + speed
        ) % 360

        self.after(40, self.animate_core)

    # =========================================================
    # CHAT
    # =========================================================

    def create_chat_section(self) -> None:
        chat_container = ctk.CTkFrame(
            self.main_area,
            corner_radius=16,
            fg_color="#071018",
            border_width=1,
            border_color="#123341"
        )
        chat_container.grid(
            row=2,
            column=0,
            padx=30,
            pady=(5, 18),
            sticky="nsew"
        )

        chat_container.grid_columnconfigure(0, weight=1)
        chat_container.grid_rowconfigure(0, weight=1)

        self.chat_box = ctk.CTkTextbox(
            chat_container,
            font=ctk.CTkFont(size=15),
            wrap="word",
            corner_radius=12,
            fg_color="#071018",
            text_color="#C7E0EA",
            border_width=0
        )
        self.chat_box.grid(
            row=0,
            column=0,
            padx=14,
            pady=14,
            sticky="nsew"
        )

        self.chat_box.configure(state="disabled")

    def add_message(self, sender: str, message: str) -> None:
        self.chat_box.configure(state="normal")

        if sender == "JAX":
            header = "JAX  //  "
        else:
            header = "EYÜP  //  "

        self.chat_box.insert("end", header)
        self.chat_box.insert("end", f"{message}\n\n")

        self.chat_box.configure(state="disabled")
        self.chat_box.see("end")

    # =========================================================
    # INPUT
    # =========================================================

    def create_input_section(self) -> None:
        input_frame = ctk.CTkFrame(
            self.main_area,
            corner_radius=14,
            fg_color="#071018",
            border_width=1,
            border_color="#123341"
        )
        input_frame.grid(
            row=3,
            column=0,
            padx=30,
            pady=(0, 28),
            sticky="ew"
        )

        input_frame.grid_columnconfigure(0, weight=1)

        self.message_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="JAX'a bir komut ver...",
            height=50,
            border_width=0,
            corner_radius=9,
            fg_color="#0B1821",
            text_color="#E0F7FF",
            font=ctk.CTkFont(size=15)
        )
        self.message_entry.grid(
            row=0,
            column=0,
            padx=(12, 6),
            pady=12,
            sticky="ew"
        )

        self.message_entry.bind(
            "<Return>",
            self.send_message_event
        )

        self.microphone_button = ctk.CTkButton(
            input_frame,
            text="🎤",
            width=54,
            height=50,
            corner_radius=9,
            command=self.start_listening
        )
        self.microphone_button.grid(
            row=0,
            column=1,
            padx=6,
            pady=12
        )

        self.send_button = ctk.CTkButton(
            input_frame,
            text="GÖNDER",
            width=115,
            height=50,
            corner_radius=9,
            font=ctk.CTkFont(size=12, weight="bold"),
            command=self.send_message
        )
        self.send_button.grid(
            row=0,
            column=2,
            padx=(6, 12),
            pady=12
        )

    # =========================================================
    # STATUS
    # =========================================================

    def update_status(self, status: str) -> None:
        self.current_status = status

        status_data = {
            "ONLINE": (
                "SİSTEM HAZIR",
                "● ONLINE",
                "#35E58A"
            ),
            "LISTENING": (
                "DİNLİYORUM...",
                "● LISTENING",
                "#35E58A"
            ),
            "THINKING": (
                "ANALİZ EDİYOR...",
                "● PROCESSING",
                "#A86BFF"
            ),
            "SPEAKING": (
                "YANIT AKTARILIYOR...",
                "● SPEAKING",
                "#4DD8FF"
            ),
            "ERROR": (
                "SİSTEM HATASI",
                "● ERROR",
                "#FF5B6E"
            )
        }

        label_text, top_text, color = status_data.get(
            status,
            status_data["ONLINE"]
        )

        self.status_label.configure(
            text=label_text,
            text_color=color
        )

        self.top_status.configure(
            text=top_text,
            text_color=color
        )

    # =========================================================
    # MESSAGE PROCESSING
    # =========================================================

    def send_message_event(self, event=None) -> None:
        self.send_message()

    def set_controls_enabled(self, enabled: bool) -> None:
        state = "normal" if enabled else "disabled"

        self.send_button.configure(state=state)
        self.microphone_button.configure(state=state)
        self.message_entry.configure(state=state)

    def send_message(self) -> None:
        if self.is_busy:
            return

        message = self.message_entry.get().strip()

        if not message:
            return

        self.message_entry.delete(0, "end")
        self.process_user_message(message)

    def process_user_message(self, message: str) -> None:
        self.is_busy = True

        self.add_message("EYÜP", message)
        self.set_controls_enabled(False)
        self.update_status("THINKING")

        thread = threading.Thread(
            target=self.get_jax_response,
            args=(message,),
            daemon=True
        )
        thread.start()

    # =========================================================
    # MICROPHONE
    # =========================================================

    def start_listening(self) -> None:
        if self.is_busy:
            return

        self.is_busy = True
        self.set_controls_enabled(False)
        self.update_status("LISTENING")
        self.microphone_button.configure(text="...")

        thread = threading.Thread(
            target=self.listen_to_user,
            daemon=True
        )
        thread.start()

    def listen_to_user(self) -> None:
        try:
            message = listen()
        except Exception as error:
            print(f"Mikrofon hatası: {error}")
            message = ""

        self.after(
            0,
            lambda: self.handle_listening_result(message)
        )

    def handle_listening_result(self, message: str) -> None:
        self.microphone_button.configure(text="🎤")

        if not message:
            self.update_status("ERROR")
            self.is_busy = False
            self.set_controls_enabled(True)

            self.after(
                1500,
                lambda: self.update_status("ONLINE")
            )
            return

        self.add_message("EYÜP", message)
        self.update_status("THINKING")

        thread = threading.Thread(
            target=self.get_jax_response,
            args=(message,),
            daemon=True
        )
        thread.start()

    # =========================================================
    # AI RESPONSE
    # =========================================================

    def get_jax_response(self, message: str) -> None:
        try:
            response = agent.process(message)
        except Exception as error:
            response = f"Bir hata oluştu: {error}"

        self.after(
            0,
            lambda: self.show_jax_response(response)
        )

    def show_jax_response(self, response: str) -> None:
        self.add_message("JAX", response)
        self.update_status("SPEAKING")

        thread = threading.Thread(
            target=self.speak_response,
            args=(response,),
            daemon=True
        )
        thread.start()

    def speak_response(self, response: str) -> None:
        if self.voice_enabled:
         try:
            speak(response)
         except Exception as error:
            print(f"Ses hatası: {error}")

        self.after(0, self.finish_response)


    def finish_response(self) -> None:
        self.is_busy = False
        self.update_status("ONLINE")
        self.set_controls_enabled(True)
        self.message_entry.focus()

    # =========================================================
    # CLOCK
    # =========================================================
    def open_settings(self) -> None:
        """Ayarlar penceresini açar."""

        if (
            self.settings_window is not None
            and self.settings_window.winfo_exists()
        ):
            self.settings_window.focus()
            return

        self.settings_window = SettingsWindow(self)
        
    def update_clock(self) -> None:
        current_time = datetime.now().strftime("%H:%M")
        self.clock_label.configure(text=current_time)
        self.after(1000, self.update_clock)


if __name__ == "__main__":
    app = JaxApp()
    app.mainloop()