"""Director: knows the *order* of steps, not the concrete parts.

Swap the builder → same recipe, different product.
"""

from builders import ComputerBuilder
from product import Computer


class Director:
    def __init__(self, builder: ComputerBuilder | None = None) -> None:
        self._builder = builder

    @property
    def builder(self) -> ComputerBuilder:
        if self._builder is None:
            raise RuntimeError("No builder assigned. Set director.builder first.")
        return self._builder

    @builder.setter
    def builder(self, builder: ComputerBuilder) -> None:
        self._builder = builder

    def build_minimal(self) -> Computer:
        """Recipe: CPU + RAM + storage only (no GPU step / no extras)."""
        self.builder.build_cpu()
        self.builder.build_ram()
        self.builder.build_storage()
        return self.builder.get_result()

    def build_full(self) -> Computer:
        """Recipe: every step, including optional extras."""
        self.builder.build_cpu()
        self.builder.build_ram()
        self.builder.build_storage()
        self.builder.build_gpu()
        self.builder.add_extras()
        return self.builder.get_result()
