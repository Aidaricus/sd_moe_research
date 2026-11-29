"""moe_tools_mcp — инструмент MCP для проверки терминологии статьи по MoE."""
from __future__ import annotations

import json
import re
import sys
import os
from pathlib import Path

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    try:
        from mcp.server.mcpserver import MCPServer as FastMCP
    except ImportError:
        class FastMCP:     # type: ignore[no-redef]
            def __init__(self, name: str) -> None:
                self.name = name
            def tool(self):
                return lambda f: f
            def run(self) -> None:
                sys.exit("нет пакета mcp")

if sys.platform == "win32":
    for _stream in (sys.stdin, sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except Exception:
            pass

mcp = FastMCP("moe-tools")

RULES: list[tuple[str, str]] = [
    (r"\bMoe\b|\bmoe\b", "Аббревиатура Mixture-of-Experts пишется строго как MoE."),
    (r"целевая.*draft|draft.*целевая", "Конфликт терминов: draft — это черновая модель, а не целевая (target)."),
    (r"Qwen.*draft|draft.*Qwen", "Ошибка ролей: Qwen выступает как целевая модель, а не draft.")
]

def lint_moe(text: str) -> list[dict]:
    found = []
    for number, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith(("%", "```", "|", "#")):      
            continue
        for pattern, note in RULES:
            for m in re.finditer(pattern, line, flags=re.IGNORECASE):
                found.append({"line": number, "text": m.group(0), "note": note})
    return found

@mcp.tool()
def moe_lint(path: str) -> str:
    """Проверить текст черновика статьи по MoE на корректность терминологии предметной области.
    Вызывать для проверки черновиков перед сдачей результата критиком.
    path — путь к файлу .md или .txt относительно папки проекта.
    Возвращает JSON со списком замечаний. Файл не меняется."""
    f = Path(path).expanduser()
    if not f.is_file():
        return json.dumps({"error": f"нет файла {path}"}, ensure_ascii=False)
    found = lint_moe(f.read_text(encoding="utf-8", errors="replace"))
    return json.dumps({"file": path, "findings": len(found), "items": found[:50]}, ensure_ascii=False, indent=1)

def selftest() -> None:
    test_path = "test_draft.md"
    bad_text = "В этой работе исследуется Moe архитектура.\nПри этом Qwen используется как draft модель.\n"
    Path(test_path).write_text(bad_text, encoding="utf-8")
    
    res = json.loads(moe_lint(test_path))
    os.remove(test_path)
    
    if res.get("findings", 0) > 0:
        print("moe_lint: проверки пройдены; пример замечания:", json.dumps(res["items"][0], ensure_ascii=False))
        sys.exit(0)
    else:
        print("moe_lint: проверки провалены")
        sys.exit(1)

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif "--lint" in sys.argv:          
        print(moe_lint(sys.argv[sys.argv.index("--lint") + 1]))
    else:
        mcp.run()