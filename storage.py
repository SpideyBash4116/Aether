import json

class Storage:
    @staticmethod
    def save_vars(filename, variables):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(variables, f, default=str, indent=2)
            print(f"Saved memory to '{filename}'")
        except Exception as e:
            print(f"Save Error: {e}")

    @staticmethod
    def load_vars(filename, variables, types_dict):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            for k, v in data.items():
                variables[k] = v
                types_dict[k] = type(v).__name__
            print(f"Loaded memory from '{filename}'")
        except Exception as e:
            print(f"Load Error: {e}")