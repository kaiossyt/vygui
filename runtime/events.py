class EventManager:
    def __init__(self):
        self.callbacks = {}
        self.dispatcher = None

    def set_dispatcher(self, dispatcher):
        self.dispatcher = dispatcher

    def register(self, component, event, callback):
        key = (id(component), event)

        self.callbacks[key] = callback

    def trigger(self, component, event):
        key = (id(component), event)

        callback = self.callbacks.get(key)

        if callback is None:
            return

        if self.dispatcher is None:
            raise RuntimeError(
                "VYGUI callback dispatcher is not configured."
            )

        self.dispatcher(callback)


events = EventManager()
