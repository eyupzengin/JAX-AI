from collections.abc import Callable

from tools.desktop import (
    open_calculator,
    open_chrome,
    open_notepad,
    open_vscode,
)


ToolFunction = Callable[[], str]


TOOLS: dict[str, ToolFunction] = {
    "notepad": open_notepad,
    "calculator": open_calculator,
    "chrome": open_chrome,
    "vscode": open_vscode,
}


TOOL_ALIASES: dict[str, str] = {
    "not defteri": "notepad",
    "notepad": "notepad",

    "hesap makinesi": "calculator",
    "calculator": "calculator",

    "chrome": "chrome",
    "google chrome": "chrome",
    "tarayıcı": "chrome",

    "vscode": "vscode",
    "vs code": "vscode",
    "visual studio code": "vscode",
}


def execute_tool(tool_name: str) -> str:
    """İzin verilen aracı çalıştırır."""

    normalized_name = tool_name.lower().strip()
    actual_name = TOOL_ALIASES.get(normalized_name, normalized_name)

    tool = TOOLS.get(actual_name)

    if tool is None:
        return f"'{tool_name}' adlı araç bulunamadı."

    try:
        return tool()
    except OSError as error:
        return f"Araç çalıştırılamadı: {error}"