"""Minimal selector mocks."""


class TextSelectorType:
    PASSWORD = "password"


class TextSelectorConfig(dict):
    pass


class TextSelector:
    def __init__(self, config):
        self.config = config

    def __call__(self, value):
        return value
