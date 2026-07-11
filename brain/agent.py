from core.chat import ask_jax


class JaxAgent:
    """JAX'ın yapay zekâ ve araç sistemini yöneten ana sınıfı."""

    def process(self, message: str) -> str:
        """Kullanıcı mesajını işler ve JAX yanıtını döndürür."""

        clean_message = message.strip()

        if not clean_message:
            return "Komut algılanamadı."

        return ask_jax(clean_message)


agent = JaxAgent()