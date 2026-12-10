
from Input.user_inputs import UserInputs
import tkinter as tk


def addReplacementField(parent):
    replacements_frame = tk.Frame(parent)
    replacements_frame.grid(row=4, column=1)
    replacement_rows = []

    def add_replacement():
        replacement = (tk.StringVar(), tk.StringVar())
        row_frame = tk.Frame(replacements_frame, pady=10)
        row_frame.grid(row=len(replacement_rows), column=0)
        replacement_rows.append(row_frame)
        UserInputs().replacements.append(replacement)

        tk.Entry(row_frame, textvariable=replacement[0], width=20).grid(row=0, column=0)
        tk.Label(row_frame, text=" => ").grid(row=0, column=1, padx=5)
        tk.Entry(row_frame, textvariable=replacement[1], width=20).grid(
            row=0, column=2
        )

        def remove_replacement():
            index = replacement_rows.index(row_frame)
            UserInputs().replacements.pop(index)
            replacement_rows.pop(index)
            row_frame.destroy()
            for row_index, remaining_row in enumerate(replacement_rows):
                remaining_row.grid_configure(row=row_index)

        tk.Button(
            row_frame,
            text="-",
            command=remove_replacement,
        ).grid(row=0, column=3, padx=(10, 0))

    tk.Label(parent, text="Replacements:").grid(row=3, column=1)
    tk.Button(parent, text="+", command=add_replacement).grid(row=3, column=2)
