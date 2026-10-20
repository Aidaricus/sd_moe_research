import sys
from pathlib import Path

# Получаем аргументы командной строки из AGENTS.md: review.md и claims.csv
args = sys.argv[1:]
review_file = Path(args[0]) if len(args) > 0 else Path("review.md")
claims_file = Path(args[1]) if len(args) > 1 else Path("claims.csv")

errors = []

# 1. Проверяем существование файла рецензии
if not review_file.is_file():
    errors.append(f"Нет файла рецензии: {review_file}")
else:
    content = review_file.read_text(encoding="utf-8")
    # Проверяем наличие ключевых секций по шаблону конференции
    required_sections = ["краткое изложение", "сильные", "слабые", "рекомендац"]
    for sec in required_sections:
        if sec not in content.lower():
            errors.append(f"В рецензии не найден обязательный раздел или слово: '{sec}'")

# 2. Проверяем файл с утверждениями (claims.csv)
if not claims_file.is_file():
    errors.append(f"Нет файла с утверждениями: {claims_file}")
else:
    lines = claims_file.read_text(encoding="utf-8").strip().splitlines()
    # Заголовок + минимум 5 строк с утверждениями
    if len(lines) < 6:
        errors.append(f"В файле claims.csv слишком мало строк: {len(lines)} (нужно минимум 5 утверждений + заголовок)")

if errors:
    print("\n".join(errors))
    sys.exit(1)
else:
    print("принято")
    sys.exit(0)