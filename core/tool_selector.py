from tools.manager import execute_tool


def try_execute_tool(message: str):
    text = message.lower()

    if "not defteri" in text:
        return execute_tool("notepad")

    if "hesap makinesi" in text:
        return execute_tool("calculator")

    return None