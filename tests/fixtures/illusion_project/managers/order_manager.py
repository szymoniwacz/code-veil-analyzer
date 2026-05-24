"""Illusion fixture: manager pass-through."""

from services.engine import Engine


class OrderManager:
    def __init__(self) -> None:
        self.engine = Engine()

    def run(self) -> int:
        return self.engine.run()
