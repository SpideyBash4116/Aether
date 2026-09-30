import ast
import json
import os
import math
import datetime
import random
from evaluator import Evaluator
from storage import Storage

class Aether:
    def __init__(self):
        self.variables = {}
        self.types = {}
        self.history = []
        self.evaluator = Evaluator(self.variables)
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
        print(f"{'time':<14} | Show the time and date")
        print(f"{'rand':<14} | Show a random integer")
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
                if lower == 'time':
                    print(datetime.datetime.now().strftime("%Y-$m-$d $H:$M:$S"))
                    continue
                if lower.startswith('rand'):
                    print(random.randint(1, 100))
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

    try:
        result = self.evaluator.safe_eval(line)
        print(result)
    except Exception as e:
        print(f"Logic Error: {e}")

if __name__ == "__main__":
    Aether().run()