import ast
import math

class Evaluator:
    def __init__(self, variables):
        self.variables = variables
        self.safe_functions = {
            'sqrt': math.sqrt,
            'abs': abs,
            'round': round,
            'max': max,
            'min': min
        }

    def safe_eval(self, expr):
        node = ast.parse(expr, mode='eval')
        return self._eval_node(node.body)

    def _eval_node(self, node):
        if isinstance(node, ast.Constant):
            return node.value

        if isinstance(node, ast.Name):
            if node.id in self.variables:
                return self.variables[node.id]
            raise NameError(f"Unknown variable '{node.id}'")

        if isinstance(node, ast.BinOp):
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            op = node.op
            if isinstance(op, ast.Add): return left + right
            if isinstance(op, ast.Sub): return left - right
            if isinstance(op, ast.Mult): return left * right
            if isinstance(op, ast.Div): return left / right
            if isinstance(op, ast.Pow): return left ** right

        raise TypeError("Unsupported expression")