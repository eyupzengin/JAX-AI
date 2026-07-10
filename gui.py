import threading
import customtkinter as ctk

from core.chat import ask_jax


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class JaxApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()

        self.title("JAX AI")
        self.geometry("900x650")
        self.minsize(700, 500)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.create_header()
        self.create_chat_area()
        self.create_input_area()

        self.add_message(
            "JAX",
            "Sistemler aktif. Size nasıl yardımcı olabilirim?"
        )

    def create_header(self) -> None:
        header = ctk.CTkFrame(
            self,
            height=90,
            corner_radius=0
        )
        header.grid(row=0, column=0, sticky="ew")
        header.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            header,
            text="JAX",
            font=ctk.CTkFont(size=34, weight="bold")
        )
        title.grid(row=0, column=0, pady=(15, 0))

        self.status_label = ctk.CTkLabel(
            header,
            text="● ÇEVRİM İÇİ",
            font=ctk.CTkFont(size=13)
        )
        self.status_label.grid(row=1, column=0, pady=(0, 12))

    def create_chat_area(self) -> None:
        self.chat_box = ctk.CTkTextbox(
            self,
            font=ctk.CTkFont(size=16),
            wrap="word",
            corner_radius=12
        )
        self.chat_box.grid(
            row=1,
            column=0,
            padx=20,
            pady=20,
            sticky="nsew"
        )

        self.chat_box.configure(state="disabled")

    def create_input_area(self) -> None:
        input_frame = ctk.CTkFrame(self)
        input_frame.grid(
            row=2,
            column=0,
            padx=20,
            pady=(0, 20),
            sticky="ew"
        )
        input_frame.grid_columnconfigure(0, weight=1)

        self.message_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="JAX'a bir şey yaz...",
            height=45,
            font=ctk.CTkFont(size=15)
        )
        self.message_entry.grid(
            row=0,
            column=0,
            padx=(10, 5),
            pady=10,
            sticky="ew"
        )

        self.message_entry.bind("<Return>", self.send_message_event)

        self.send_button = ctk.CTkButton(
            input_frame,
            text="Gönder",
            width=110,
            height=45,
            command=self.send_message
        )
        self.send_button.grid(
            row=0,
            column=1,
            padx=(5, 10),
            pady=10
        )

    def add_message(self, sender: str, message: str) -> None:
        self.chat_box.configure(state="normal")

        self.chat_box.insert(
            "end",
            f"{sender}\n{message}\n\n"
        )

        self.chat_box.configure(state="disabled")
        self.chat_box.see("end")

    def send_message_event(self, event) -> None:
        self.send_message()

    def send_message(self) -> None:
        message = self.message_entry.get().strip()

        if not message:
            return

        self.message_entry.delete(0, "end")
        self.add_message("SEN", message)

        self.send_button.configure(state="disabled")
        self.message_entry.configure(state="disabled")
        self.status_label.configure(text="● DÜŞÜNÜYOR")

        thread = threading.Thread(
            target=self.get_jax_response,
            args=(message,),
            daemon=True
        )
        thread.start()

    def get_jax_response(self, message: str) -> None:
        try:
            response = ask_jax(message)

        except Exception as error:
            response = f"Bir hata oluştu: {error}"

        self.after(
            0,
            lambda: self.show_jax_response(response)
        )

    def show_jax_response(self, response: str) -> None:
        self.add_message("JAX", response)

        self.status_label.configure(text="● ÇEVRİM İÇİ")
        self.send_button.configure(state="normal")
        self.message_entry.configure(state="normal")
        self.message_entry.focus()


if __name__ == "__main__":
    app = JaxApp()
    app.mainloop()