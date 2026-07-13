import customtkinter as ctk


class SettingsWindow(ctk.CTkToplevel):
    """JAX uygulamasının ayarlar penceresi."""

    def __init__(self, app) -> None:
        super().__init__(app)

        self.app = app

        self.title("JAX Ayarları")
        self.geometry("420x320")
        self.resizable(False, False)
        self.transient(app)

        self.create_widgets()

    def create_widgets(self) -> None:
        title = ctk.CTkLabel(
            self,
            text="SİSTEM AYARLARI",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#4DD8FF"
        )
        title.pack(pady=(25, 20))

        self.voice_switch = ctk.CTkSwitch(
            self,
            text="Sesli yanıtları etkinleştir",
            command=self.toggle_voice,
            font=ctk.CTkFont(size=14)
        )
        self.voice_switch.pack(
            anchor="w",
            padx=40,
            pady=12
        )

        if self.app.voice_enabled:
            self.voice_switch.select()

        self.top_switch = ctk.CTkSwitch(
            self,
            text="JAX her zaman üstte kalsın",
            command=self.toggle_always_on_top,
            font=ctk.CTkFont(size=14)
        )
        self.top_switch.pack(
            anchor="w",
            padx=40,
            pady=12
        )

        if self.app.always_on_top:
            self.top_switch.select()

        close_button = ctk.CTkButton(
            self,
            text="KAPAT",
            width=130,
            height=40,
            command=self.destroy
        )
        close_button.pack(side="bottom", pady=25)

    def toggle_voice(self) -> None:
        self.app.voice_enabled = bool(
            self.voice_switch.get()
        )

    def toggle_always_on_top(self) -> None:
        self.app.always_on_top = bool(
            self.top_switch.get()
        )

        self.app.attributes(
            "-topmost",
            self.app.always_on_top
        )