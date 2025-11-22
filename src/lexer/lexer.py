from enum import Enum

Char = str

class State(Enum):
    pass

class Lexer:
    def __init__(self, input_stream: list[Char]):
        self.input_stream = input_stream

    def process(self) -> None:
        print(self.input_stream)