"""
Algorithms Package Initializer
"""

from . import naive
from . import kmp
from . import rabinkarp
from . import boyermoore

ALGORITHMS = {
    "Naive": naive,
    "KMP": kmp,
    "Rabin-Karp": rabinkarp,
    "Boyer-Moore": boyermoore
}

__all__ = ["naive", "kmp", "rabinkarp", "boyermoore", "ALGORITHMS"]
