"""
memory.py
---------
256 bytes of RAM (8-bit address bus -> 2^8 = 256 cells).

Each cell holds an 8-bit value. Real hardware would be SRAM chips
addressed by the MAR (Memory Address Register).
"""


class Memory:
    SIZE = 256  # 8-bit address bus

    def __init__(self):
        self.cells = [0] * self.SIZE

    def read(self, address: int) -> int:
        return self.cells[address & 0xFF]

    def write(self, address: int, value: int) -> None:
        self.cells[address & 0xFF] = value & 0xFF

    def load_program(self, program: list[int], start: int = 0) -> None:
        """Load a list of bytes into memory starting at `start`."""
        for i, byte in enumerate(program):
            self.write(start + i, byte)

    def dump(self, start: int = 0, end: int = 32) -> str:
        """Hex dump of a memory range for debugging."""
        lines = []
        for addr in range(start, min(end, self.SIZE), 8):
            row = " ".join(f"{self.cells[addr + i]:02X}" for i in range(8))
            lines.append(f"{addr:02X}: {row}")
        return "\n".join(lines)
