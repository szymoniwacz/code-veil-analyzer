"""Illusion fixture: handler pass-through."""

from services.engine import Engine


class RequestHandler:
    def __init__(self) -> None:
        self.engine = Engine()

    def handle(self) -> int:
        return self.engine.run()
