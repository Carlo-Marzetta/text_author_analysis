from Input.user_inputs import UserInputs
from data_manager import DataManager
from TextAnalysis.analyzer import getDismantledInputFiles
import tkinter as tk
from tkinter import ttk


def addReplacementField(parent, row=4, on_change=None):
    parent.columnconfigure(1, weight=1)

    section = ttk.LabelFrame(parent, text="Replacements", padding=(10, 8))
    section.grid(row=row, column=1, columnspan=2, sticky="ew", pady=(8, 0))
    section.columnconfigure(0, weight=1)

    rows_frame = ttk.Frame(section)
    rows_frame.grid(row=0, column=0, sticky="ew")
    rows_frame.columnconfigure(0, weight=1)
    replacement_rows = []

    def add_replacement_row(replacement):
        row_frame = ttk.Frame(rows_frame)
        row_frame.grid(row=len(replacement_rows), column=0, sticky="ew", pady=3)
        row_frame.columnconfigure(0, weight=1)
        row_frame.columnconfigure(2, weight=1)
        replacement_rows.append(row_frame)

        if on_change is not None:
            for value in replacement:
                value.trace_add("write", on_change)

        ttk.Entry(row_frame, textvariable=replacement[0], width=24).grid(
            row=0, column=0, sticky="ew"
        )
        ttk.Label(row_frame, text="=>", padding=(8, 0)).grid(row=0, column=1)
        ttk.Entry(row_frame, textvariable=replacement[1], width=24).grid(
            row=0, column=2, sticky="ew"
        )

        def remove_replacement():
            index = replacement_rows.index(row_frame)
            UserInputs().replacements.pop(index)
            replacement_rows.pop(index)
            row_frame.destroy()
            for row_index, remaining_row in enumerate(replacement_rows):
                remaining_row.grid_configure(row=row_index)
            if on_change is not None:
                on_change()

        ttk.Button(row_frame, text="Remove", command=remove_replacement).grid(
            row=0, column=3, padx=(8, 0)
        )

    def update_replacements():
        for row_frame in replacement_rows:
            row_frame.destroy()
        replacement_rows.clear()
        for replacement in UserInputs().replacements:
            add_replacement_row(replacement)

    def add_replacement():
        replacement = (tk.StringVar(), tk.StringVar())
        UserInputs().replacements.append(replacement)
        add_replacement_row(replacement)
        if on_change is not None:
            on_change()

    UserInputs().update_replacements_ui = update_replacements
    update_replacements()

    ttk.Button(section, text="Add replacement", command=add_replacement).grid(
        row=1, column=0, sticky="e", pady=(6, 0)
    )


def addSeparatorField(parent, row=5, on_change=None):
    section = ttk.LabelFrame(parent, text="Separators", padding=(10, 8))
    section.grid(row=row, column=1, columnspan=2, sticky="ew", pady=(8, 0))
    section.columnconfigure(0, weight=1)

    rows_frame = ttk.Frame(section)
    rows_frame.grid(row=0, column=0, sticky="ew")
    rows_frame.columnconfigure(0, weight=1)
    separator_rows = []

    def add_separator_row(separator):
        row_frame = ttk.Frame(rows_frame)
        row_frame.grid(row=len(separator_rows), column=0, sticky="ew", pady=3)
        row_frame.columnconfigure(0, weight=1)
        separator_rows.append(row_frame)

        if on_change is not None:
            separator.trace_add("write", on_change)

        ttk.Entry(row_frame, textvariable=separator, width=24).grid(
            row=0, column=0, sticky="ew"
        )

        def remove_separator():
            index = separator_rows.index(row_frame)
            UserInputs().separators.pop(index)
            separator_rows.pop(index)
            row_frame.destroy()
            for row_index, remaining_row in enumerate(separator_rows):
                remaining_row.grid_configure(row=row_index)
            if on_change is not None:
                on_change()

        ttk.Button(row_frame, text="Remove", command=remove_separator).grid(
            row=0, column=1, padx=(8, 0)
        )

    def update_separators():
        for row_frame in separator_rows:
            row_frame.destroy()
        separator_rows.clear()
        for separator in UserInputs().separators:
            add_separator_row(separator)

    def add_separator():
        separator = tk.StringVar()
        UserInputs().separators.append(separator)
        add_separator_row(separator)
        if on_change is not None:
            on_change()

    UserInputs().update_separators_ui = update_separators
    update_separators()

    ttk.Button(section, text="Add separator", command=add_separator).grid(
        row=1, column=0, sticky="e", pady=(6, 0)
    )


def addPreviews(parent, row=6):
    preview = ttk.LabelFrame(parent, text="Dismantled preview", padding=(10, 8))
    preview.grid(row=row, column=1, columnspan=2, sticky="ew", pady=(8, 0))
    preview.columnconfigure(0, weight=1)

    columns_frame = ttk.Frame(preview)
    columns_frame.grid(row=0, column=0, sticky="ew")
    pending_refresh = None
    displayed_column_count = 0

    def refresh_preview():
        nonlocal pending_refresh, displayed_column_count
        pending_refresh = None

        user_inputs = UserInputs()
        data_object = DataManager.getCurrentDataObject()
        if user_inputs.inputs:
            replacements = [
                [source.get(), replacement.get()]
                for source, replacement in user_inputs.replacements
            ]
            separators = [separator.get() for separator in user_inputs.separators]
            data_object.setDismantled(
                getDismantledInputFiles(user_inputs.inputs, replacements, separators)
            )

        for column_index in range(displayed_column_count):
            columns_frame.columnconfigure(column_index, weight=0)
        for child in columns_frame.winfo_children():
            child.destroy()

        columns = data_object.getDismantled()
        if not columns:
            ttk.Label(columns_frame, text="Not available.").grid(
                row=0, column=0, sticky="w"
            )
            displayed_column_count = 1
            return

        displayed_column_count = len(columns)
        for column_index, values in enumerate(columns):
            background = "#f2f4f7" if column_index % 2 == 0 else "#e7edf3"
            column = tk.Frame(columns_frame, background=background, padx=6, pady=6)
            column.grid(row=0, column=column_index, sticky="nsew", padx=(0, 6))
            columns_frame.columnconfigure(column_index, weight=1)
            column.columnconfigure(0, weight=1)
            column.rowconfigure(1, weight=1)

            tk.Label(
                column,
                text=f"Text {column_index + 1}",
                anchor="w",
                background=background,
            ).grid(row=0, column=0, sticky="ew", pady=(0, 4))

            text = tk.Text(
                column,
                width=30,
                height=12,
                wrap="word",
                background=background,
                borderwidth=0,
                highlightthickness=0,
            )
            scrollbar = ttk.Scrollbar(column, orient="vertical", command=text.yview)
            text.configure(yscrollcommand=scrollbar.set)
            text.insert("1.0", "\n----------------------------\n".join(values))
            text.configure(state="disabled")
            text.grid(row=1, column=0, sticky="nsew")
            scrollbar.grid(row=1, column=1, sticky="ns")

    def schedule_preview_refresh(*args):
        nonlocal pending_refresh
        if pending_refresh is not None:
            preview.after_cancel(pending_refresh)
        pending_refresh = preview.after(1000, refresh_preview)

    refresh_preview()
    UserInputs().originFile.trace_add("write", schedule_preview_refresh)
    return schedule_preview_refresh
