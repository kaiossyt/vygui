import tkinter as tk
from tkinter import ttk, messagebox

from . import components
from .events import events


def set_callback_dispatcher(dispatcher):
    events.set_dispatcher(dispatcher)


def create(title, width, height):
    root = tk.Tk()

    root.title(str(title))
    root.geometry(f"{int(width)}x{int(height)}")

    root.minsize(200, 150)

    root.configure(padx=10, pady=10)

    root.vygui_components = []

    return root


def text(app, content):
    widget = components.create_label(
        app,
        content
    )

    app.vygui_components.append(widget)

    return widget


def button(app, label):
    widget = components.create_button(
        app,
        label
    )

    app.vygui_components.append(widget)

    return widget


def input_field(app, placeholder=""):
    widget = components.create_input(
        app,
        placeholder
    )

    app.vygui_components.append(widget)

    return widget


def checkbox(app, label):
    widget = components.create_checkbox(
        app,
        label
    )

    app.vygui_components.append(widget)

    return widget


def slider(app, minimum, maximum):
    widget = components.create_slider(
        app,
        minimum,
        maximum
    )

    app.vygui_components.append(widget)

    return widget


def set_text(component, content):
    component.configure(text=str(content))


def get_text(component):
    if hasattr(component, "variable"):
        return component.variable.get()

    return component.cget("text")


def on(component, event, callback):
    if event != "click":
        raise ValueError(
            f"Unsupported VYGUI event: {event}"
        )

    if not isinstance(component, ttk.Button):
        raise TypeError(
            "Click events can only be registered on buttons."
        )

    component.configure(
        command=lambda: events.trigger(component, event)
    )

    events.register(
        component,
        event,
        callback
    )


def message(title, content):
    messagebox.showinfo(
        str(title),
        str(content)
    )


def show(app):
    app.mainloop()


def close(app):
    app.destroy()
