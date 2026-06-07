"""
-------------------------------------------------------
Simple GUI Calculator
Name: Akinlabi Collins Ayomide
Matric no: 220404051
Course: CSC 426

Features
---------
+   Addition
-   Subtraction
*   Multiplication
/   Division
//  Floor Division
^   Exponent
%   Modulus
.   Decimal
C   Clear
-------------------------------------------------------
"""

import tkinter as tk


class Calculator:

    def __init__(self, root):
        self.root = root
        self.root.title("Simple GUI Calculator")
        self.root.geometry("420x560")
        self.root.resizable(True, True)

        # Stores the expression entered by the user
        self.expression = ""

        # Small display (shows expression)
        self.expression_label = tk.Label(
            root,
            text="",
            anchor="e",
            font=("Arial", 12),
            fg="gray"
        )
        self.expression_label.grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="nsew",
            padx=10,
            pady=(10, 0)
        )

        # Large display (shows result/current input)
        self.display = tk.Entry(
            root,
            font=("Arial", 24),
            bd=8,
            relief=tk.RIDGE,
            justify="right"
        )

        self.display.grid(
            row=1,
            column=0,
            columnspan=4,
            padx=10,
            pady=(0, 15),
            sticky="nsew"
        )

        # Make the window responsive
        for i in range(4):
            root.grid_columnconfigure(i, weight=1)

        for i in range(7):
            root.grid_rowconfigure(i, weight=1)

        # Calculator buttons
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "%", "+"],
            ["//", "^", "C", "="]
        ]

        row = 2

        for button_row in buttons:
            col = 0

            for button in button_row:

                btn = tk.Button(
                    root,
                    text=button,
                    font=("Arial", 16),
                    command=lambda value=button: self.click(value)
                )

                btn.grid(
                    row=row,
                    column=col,
                    padx=5,
                    pady=5,
                    sticky="nsew"
                )

                col += 1

            row += 1

    def click(self, value):

        # Clear everything
        if value == "C":
            self.expression = ""
            self.expression_label.config(text="")
            self.display.delete(0, tk.END)
            return

        # Calculate answer
        if value == "=":
            try:
                # Show the expression above the answer
                self.expression_label.config(text=self.expression)

                # Convert ^ to Python exponent
                expression = self.expression.replace("^", "**")

                result = eval(expression)

                self.display.delete(0, tk.END)
                self.display.insert(tk.END, str(result))

                # Continue calculations from the result
                self.expression = str(result)

            except Exception:
                self.display.delete(0, tk.END)
                self.display.insert(tk.END, "Error")
                self.expression_label.config(text="")
                self.expression = ""

            return

        # Build the expression
        self.expression += value

        # Update current display
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)


# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
