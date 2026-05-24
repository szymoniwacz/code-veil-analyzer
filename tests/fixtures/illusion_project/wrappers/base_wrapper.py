"""Illusion fixture: wrapper layer."""

from services.engine import Engine


class BaseWrapper:
    def __init__(self) -> None:
        self.engine = Engine()

    def run(self) -> int:
        return self.engine.run()
