"""
    Файл с описанием логики без gui
"""
from src.states import AllStates


class Logic:
    """Реализация логики"""
    def __init__(self, state: AllStates):
        #подключает переменные для логики
        self.states = state
