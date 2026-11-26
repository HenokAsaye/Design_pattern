"""Abstract builder and concrete builders.

Each builder knows *how* to assemble one kind of Computer,
step by step. The client never sets raw fields on Computer.
"""

from abc import ABC, abstractmethod

from product import Computer


class ComputerBuilder(ABC):
    """Abstract Builder: defines the construction steps."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        """Start a fresh product (builders are often reused)."""
        self._computer = Computer()

    @abstractmethod
    def build_cpu(self) -> None:
        ...

    @abstractmethod
    def build_ram(self) -> None:
        ...

    @abstractmethod
    def build_storage(self) -> None:
        ...

    @abstractmethod
    def build_gpu(self) -> None:
        ...

    def add_extras(self) -> None:
        """Optional step — default: do nothing."""

    def get_result(self) -> Computer:
        """Hand over the finished product and reset for the next build."""
        result = self._computer
        self.reset()
        return result


class GamingComputerBuilder(ComputerBuilder):
    """Concrete builder: high-performance gaming PC."""

    def build_cpu(self) -> None:
        self._computer.cpu = "AMD Ryzen 9"

    def build_ram(self) -> None:
        self._computer.ram = "32GB DDR5"

    def build_storage(self) -> None:
        self._computer.storage = "2TB NVMe SSD"

    def build_gpu(self) -> None:
        self._computer.gpu = "RTX 4080"

    def add_extras(self) -> None:
        self._computer.extras.append("RGB lighting")
        self._computer.extras.append("Liquid cooling")


class OfficeComputerBuilder(ComputerBuilder):
    """Concrete builder: quiet, efficient office PC."""

    def build_cpu(self) -> None:
        self._computer.cpu = "Intel Core i5"

    def build_ram(self) -> None:
        self._computer.ram = "16GB DDR4"

    def build_storage(self) -> None:
        self._computer.storage = "512GB SSD"

    def build_gpu(self) -> None:
        self._computer.gpu = "Integrated graphics"

    def add_extras(self) -> None:
        self._computer.extras.append("Wi-Fi card")
