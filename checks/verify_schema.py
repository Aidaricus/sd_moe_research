import csv
import sys

def verify_schema(file_path):
    required_cols = ["sample_id", "token_index", "layer_index", "active_experts"]
    
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for col in required_cols:
            if col not in reader.fieldnames:
                raise ValueError(f"Отсутствует обязательный столбец: {col}")
        
        for row_idx, row in enumerate(reader, start=2):
            for col in required_cols:
                val = row.get(col, "").strip()
                if not val:
                    raise ValueError(f"Строка {row_idx}: Пустое значение в столбце '{col}'")
                
                if col in ["sample_id", "token_index", "layer_index"]:
                    try:
                        int(val)
                    except ValueError:
                        raise TypeError(f"Строка {row_idx}: Столбец '{col}' должен быть целым числом, получено '{val}'")
                        
    print(f"УСПЕХ: Файл {file_path} соответствует схеме данных.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python3 verify_schema.py <путь_к_файлу.csv>")
        sys.exit(1)
    
    try:
        verify_schema(sys.argv[1])
    except Exception as e:
        print(f"ВЕРИФИКАЦИЯ ПРОВАЛЕНА: {e}")
        sys.exit(1)
