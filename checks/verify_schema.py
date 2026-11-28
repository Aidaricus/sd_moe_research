import csv
import sys
import ast

def verify_schema(file_path):
    required_cols = ["sample_id", "token_index", "layer_index", "active_experts"]
    
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        # Базовая проверка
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
            
            # Строгие свойства JetMoE
            token_idx = int(row["token_index"])
            layer_idx = int(row["layer_index"])
            
            if token_idx < 0:
                raise ValueError(f"Строка {row_idx}: token_index не может быть отрицательным")
            if layer_idx < 0 or layer_idx > 23:
                raise ValueError(f"Строка {row_idx}: layer_index должен быть от 0 до 23, получено {layer_idx}")
                
            experts_str = row["active_experts"]
            try:
                experts = ast.literal_eval(experts_str)
                if not isinstance(experts, list):
                    raise ValueError()
            except Exception:
                raise ValueError(f"Строка {row_idx}: active_experts не является списком Python ({experts_str})")
                
            if len(experts) != 2:
                raise ValueError(f"Строка {row_idx}: ожидается ровно 2 эксперта (Top-K=2), получено {len(experts)}")
                
            for exp in experts:
                if not isinstance(exp, int) or exp < 0 or exp > 7:
                    raise ValueError(f"Строка {row_idx}: ID эксперта должен быть от 0 до 7, получено {exp}")
                        
    print(f"УСПЕХ: Файл {file_path} соответствует схеме данных и строгим свойствам.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python3 verify_schema.py <путь_к_файлу.csv>")
        sys.exit(1)
    
    try:
        verify_schema(sys.argv[1])
    except Exception as e:
        print(f"ВЕРИФИКАЦИЯ ПРОВАЛЕНА: {e}")
        sys.exit(1)
