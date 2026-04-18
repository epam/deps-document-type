from ...guards import Guard, ImmutableCheck

__all__ = ["Plugin", "UnifierPlugin", "ParsingPlugin"]


class Plugin:
    command_channel = Guard[str](str, ImmutableCheck())

    def __init__(self, command_channel: str) -> None:
        self.command_channel = command_channel

    def __str__(self) -> str:
        return f"<{self.__class__.__name__}: {self.command_channel}>"

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}: {self.command_channel}>"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Plugin):
            raise ValueError("Cannot compare objects with different types.")

        return self.command_channel == other.command_channel


class UnifierPlugin(Plugin):
    pass


class ParsingPlugin(Plugin):
    pass
