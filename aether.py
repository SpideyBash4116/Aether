import ast
import json
import os
import math

class Aether:
    def __init__(self):
        self.variables = {}
        self.types = {}
        self.history = []
        # Safe functions allowed in expressions
        self.safe_functions = {
            'sqrt': math.sqrt,
            'abs': abs,
            'round': round,
            'max': max,
            'min': min,
            'sin': math.sin,
            'cos': math.cos,
            'floor': math.floor,
            'ceil': math.ceil
        }

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_help(self):
        print("\n--- AETHER COMMAND GUIDE ---")
        print(f"{'Command':<14} | {'Action'}")
        print("-" * 50)
        print(f"{'help':<14} | Show this menu")
        print(f"{'clear':<14} | Wipe terminal screen")
        print(f"{'vars':<14} | View memory and types")
        print(f"{'del <name>':<14} | Delete a variable")
        print(f"{'save <file>':<14} | Save memory to JSON")
        print(f"{'load <file>':<14} | Load memory from JSON")
        print(f"{'history':<14} | Show command history")
        print(f"{'exit':<14} | Quit Aether")
        print("-" * 50)
        print("Syntax: x := sqrt(16) + 5")
        print("-" * 50 + "\n")

    def list_vars(self):
        if not self.variables:
            print("Memory is empty.")
            return
        print(f"\n{'NAME':<10} | {'TYPE':<8} | {'VALUE'}")
        print("-" * 40)
        for name, val in self.variables.items():
            print(f"{name:<10} | {self.types.get(name, type(val).__name__):<8} | {val}")
        print()

    def run(self):
        self.clear_screen()
        print("🌌 Aether v0.2.0 | PyGo Hybrid with Functions")
        print("Type 'help' to begin.")

        while True:
            try:
                line = input("æ> ").strip()
                if not line:
                    continue
                self.history.append(line)
                lower = line.lower()
                if lower == 'exit':
                    break
                if lower == 'help':
                    self.show_help()
                    continue
                if lower == 'clear':
                    self.clear_screen()
                    continue
                if lower == 'vars':
                    self.list_vars()
                    continue
                if lower.startswith('del '):
                    self.delete_var(line[4:].strip())
                    continue
                if lower.startswith('save '):
                    self.save_vars(line[5:].strip())
                    continue
                if lower.startswith('load '):
                    self.load_vars(line[5:].strip())
                    continue
                if lower == 'history':
                    self.print_history()
                    continue

                self.evaluate(line)
            except Exception as e:
                print(f"Error: {e}")

    def save_vars(self, filename):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.variables, f, default=str, indent=2)
            print(f"Saved memory to '{filename}'")
        except Exception as e:
            print(f"Save Error: {e}")

    def load_vars(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            for k, v in data.items():
                self.variables[k] = v
                self.types[k] = type(v).__name__
            print(f"Loaded memory from '{filename}'")
        except Exception as e:
            print(f"Load Error: {e}")

    def delete_var(self, name):
        if name in self.variables:
            del self.variables[name]
            self.types.pop(name, None)
            print(f"Deleted '{name}'")
        else:
            print(f"Error: '{name}' not found.")

    def print_history(self):
        for i, cmd in enumerate(self.history, 1):
            print(f"{i:3}: {cmd}")

    def safe_eval(self, expr):
        node = ast.parse(expr, mode='eval')
        return self._eval_node(node.body)

    def _eval_node(self, node):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Num):
            return node.n
        if isinstance(node, ast.Str):
            return node.s

        if isinstance(node, ast.List):
            return [self._eval_node(elt) for elt in node.elts]
        if isinstance(node, ast.Tuple):
            return tuple(self._eval_node(elt) for elt in node.elts)
        if isinstance(node, ast.Dict):
            return {self._eval_node(k): self._eval_node(v) for k, v in zip(node.keys, node.values)}

        if isinstance(node, ast.Name):
            if node.id in self.variables:
                return self.variables[node.id]
            if node.id in ("True", "False", "None"):
                return {"True": True, "False": False, "None": None}[node.id]
            raise NameError(f"Unknown variable '{node.id}'")

        # Handle function calls safely
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                func_name = node.func.id
                if func_name in self.safe_functions:
                    args = [self._eval_node(arg) for arg in node.args]
                    return self.safe_functions[func_name](*args)
                raise TypeError(f"Function '{func_name}' is not allowed.")
            raise TypeError("Complex function calls are not allowed.")

        if isinstance(node, ast.BinOp):
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            op = node.op
            if isinstance(op, ast.Add): return left + right
            if isinstance(op, ast.Sub): return left - right
            if isinstance(op, ast.Mult): return left * right
            if isinstance(op, ast.Div): return left / right
            if isinstance(op, ast.FloorDiv): return left // right
            if isinstance(op, ast.Mod): return left % right
            if isinstance(op, ast.Pow): return left ** right
            raise TypeError("Unsupported operator")

        if isinstance(node, ast.Compare):
            left = self._eval_node(node.left)
            for op, comparator in zip(node.ops, node.comparators):
                right = self._eval_node(comparator)
                if isinstance(op, ast.Eq) and not (left == right): return False
                if isinstance(op, ast.NotEq) and not (left != right): return False
                if isinstance(op, ast.Lt) and not (left < right): return False
                if isinstance(op, ast.LtE) and not (left <= right): return False
                if isinstance(op, ast.Gt) and not (left > right): return False
                if isinstance(op, ast.GtE) and not (left >= right): return False
                left = right
            return True

        raise TypeError(f"Unsupported expression.")

    def evaluate(self, line):
        if ":=" in line:
            parts = line.split(":=", 1)
            name = parts[0].strip()
            val = self.safe_eval(parts[1].strip())
            self.variables[name] = val
            self.types[name] = type(val).__name__
            print(f"Initialized {name} = {val}")
            return

        if "=" in line and "==" not in line:
            parts = line.split("=", 1)
            name = parts[0].strip()
            val = self.safe_eval(parts[1].strip())
            self.variables[name] = val
            self.types[name] = type(val).__name__
            print(f"Updated {name} = {val}")
            return

        try:
            result = self.safe_eval(line)
            print(result)
        except Exception as e:
            print(f"Logic Error: {e}")

if __name__ == "__main__":
    Aether().run()