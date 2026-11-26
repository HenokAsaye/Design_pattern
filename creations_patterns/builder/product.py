"""The complex object being built."""

from dataclasses import dataclass, field


@dataclass
class Computer:
    cpu: str = ""
    ram: str = ""
    storage: str = ""
    gpu: str = ""
    extras: list[str] = field(default_factory=list)

    def summary(self) -> str:
        lines = [
            f"CPU:     {self.cpu or '(none)'}",
            f"RAM:     {self.ram or '(none)'}",
            f"Storage: {self.storage or '(none)'}",
            f"GPU:     {self.gpu or '(none)'}",
        ]
        if self.extras:
            lines.append(f"Extras:  {', '.join(self.extras)}")
        return "\n".join(lines)
