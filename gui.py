import tkinter as tk
from calculator import calculate


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        root.title("Calculator")
        root.resizable(False, False)

        self.display = tk.Entry(root, font=("Arial", 24), justify="right", bd=5)
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew")

        self.first = None
        self.op = None
        self.reset_next = False

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
        ]
        for text, r, c in buttons:
            tk.Button(root, text=text, font=("Arial", 18), width=4, height=2,
                      command=lambda t=text: self.on_press(t)
                      ).grid(row=r, column=c, sticky="nsew")

        tk.Button(root, text="C", font=("Arial", 18), command=self.clear
                  ).grid(row=5, column=0, columnspan=4, sticky="nsew")

    def on_press(self, key):
        if key in "0123456789.":
            if self.reset_next:
                self.display.delete(0, tk.END)
                self.reset_next = False
            self.display.insert(tk.END, key)
        elif key in "+-*/":
            self.first = float(self.display.get() or 0)
            self.op = key
            self.reset_next = True
        elif key == "=":
            if self.op is None:
                return
            try:
                second = float(self.display.get() or 0)
                result = calculate(self.first, self.op, second)
                self.show(result)
            except ZeroDivisionError:
                self.show("Error")
            self.op = None
            self.reset_next = True

    def show(self, value):
        self.display.delete(0, tk.END)
        if isinstance(value, float) and value.is_integer():
            value = int(value)
        self.display.insert(0, str(value))

    def clear(self):
        self.display.delete(0, tk.END)
        self.first = None
        self.op = None
        self.reset_next = False


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()