"""Simple Calculator GUI using Tkinter

Features:
- Addition
- Subtraction
- Multiplication
- Division

Run:
  python "Calculator GUI.py"

Optional non-GUI test mode:
  python "Calculator GUI.py" --no-gui
"""

from __future__ import annotations

import argparse
import tkinter as tk
from tkinter import messagebox
from typing import Callable


def safe_parse(value: str) -> float:
	try:
		return float(value)
	except Exception:
		raise ValueError(f"Invalid number: {value}")


def operate(op: str, a: float, b: float) -> float:
	if op == "+":
		return a + b
	if op == "-":
		return a - b
	if op == "*":
		return a * b
	if op == "/":
		if b == 0:
			raise ZeroDivisionError("Division by zero")
		return a / b
	raise ValueError("Unknown operation")


class CalculatorApp:
	def __init__(self, root: tk.Tk) -> None:
		self.root = root
		root.title("Calculator")

		self.entry_a = tk.Entry(root, width=15, font=(None, 14))
		self.entry_b = tk.Entry(root, width=15, font=(None, 14))
		self.result_var = tk.StringVar(value="")

		tk.Label(root, text="Value A:").grid(row=0, column=0, padx=6, pady=6)
		self.entry_a.grid(row=0, column=1, padx=6, pady=6)

		tk.Label(root, text="Value B:").grid(row=1, column=0, padx=6, pady=6)
		self.entry_b.grid(row=1, column=1, padx=6, pady=6)

		btn_frame = tk.Frame(root)
		btn_frame.grid(row=2, column=0, columnspan=2, pady=8)

		for i, (symbol, func) in enumerate([
			("+", self.do_add),
			("-", self.do_subtract),
			("*", self.do_multiply),
			("/", self.do_divide),
		]):
			b = tk.Button(btn_frame, text=symbol, width=6, command=func)
			b.grid(row=0, column=i, padx=4)

		tk.Label(root, text="Result:").grid(row=3, column=0, padx=6, pady=6)
		tk.Label(root, textvariable=self.result_var, width=20, anchor="w", font=(None, 12)).grid(row=3, column=1, padx=6, pady=6)

		tk.Button(root, text="Clear", command=self.clear).grid(row=4, column=0, columnspan=2, pady=8)

	def _compute(self, op: str) -> None:
		try:
			a = safe_parse(self.entry_a.get())
			b = safe_parse(self.entry_b.get())
			res = operate(op, a, b)
			# display integer if whole
			if float(res).is_integer():
				res_text = str(int(res))
			else:
				res_text = str(res)
			self.result_var.set(res_text)
		except ZeroDivisionError:
			messagebox.showerror("Error", "Division by zero is not allowed.")
			self.result_var.set("")
		except ValueError as e:
			messagebox.showerror("Error", str(e))
			self.result_var.set("")

	def do_add(self) -> None:
		self._compute("+")

	def do_subtract(self) -> None:
		self._compute("-")

	def do_multiply(self) -> None:
		self._compute("*")

	def do_divide(self) -> None:
		self._compute("/")

	def clear(self) -> None:
		self.entry_a.delete(0, tk.END)
		self.entry_b.delete(0, tk.END)
		self.result_var.set("")


def non_gui_test() -> None:
	tests = [
		("+", "2", "3", "5"),
		("-", "10", "4", "6"),
		("*", "3", "5", "15"),
		("/", "9", "3", "3"),
	]
	for op, a_str, b_str, expected in tests:
		a = safe_parse(a_str)
		b = safe_parse(b_str)
		result = operate(op, a, b)
		if float(result).is_integer():
			result_text = str(int(result))
		else:
			result_text = str(result)
		print(f"{a} {op} {b} = {result_text} (expected {expected})")


def main() -> None:
	parser = argparse.ArgumentParser(description="Calculator GUI using Tkinter")
	parser.add_argument("--no-gui", action="store_true", help="Run quick non-GUI tests and exit")
	args = parser.parse_args()

	if args.no_gui:
		non_gui_test()
		return

	root = tk.Tk()
	app = CalculatorApp(root)
	root.mainloop()


if __name__ == "__main__":
	main()

