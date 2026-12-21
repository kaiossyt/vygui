import tkinter as tk
from tkinter import ttk


def create_label(parent, content):
    widget = ttk.Label(
        parent,
        text=str(content)
    )

    widget.pack(padx=10, pady=5)

    return widget


def create_button(parent, label, callback=None):
    widget = ttk.Button(
        parent,
        text=str(label),
        command=callback
    )

    widget.pack(padx=10, pady=5)

    return widget


def create_input(parent, placeholder=""):
    variable = tk.StringVar()

    widget = ttk.Entry(
        parent,
        textvariable=variable
    )

    widget.pack(
        padx=10,
        pady=5,
        fill="x"
    )

    widget.variable = variable
    widget.placeholder = placeholder

    return widget


def create_checkbox(parent, label):
    variable = tk.BooleanVar(value=False)

    widget = ttk.Checkbutton(
        parent,
        text=str(label),
        variable=variable
    )

    widget.pack(padx=10, pady=5)

    widget.variable = variable

    return widget


def create_slider(parent, minimum, maximum):
    variable = tk.DoubleVar(value=minimum)

    widget = ttk.Scale(
        parent,
        from_=minimum,
        to=maximum,
        variable=variable
    )

    widget.pack(
        padx=10,
        pady=5,
        fill="x"
    )

    widget.variable = variable

    return widget
