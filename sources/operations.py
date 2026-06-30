"""
operations.py — kumpulan operasi kalkulator.

Penjumlahan tetap mendelegasikan ke modul `calc` (calc.calc) supaya
logika inti & unit test yang sudah ada pada Proyek 1 tetap dipakai ulang.
"""

import calc


class DivisionByZeroError(Exception):
    """Dilemparkan saat pembagian dengan nol."""


def add(a, b):
    # Reuse fungsi inti dari Proyek 1.
    return calc.calc(a, b)


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise DivisionByZeroError("Tidak bisa membagi dengan nol.")
    return a / b


# Peta operasi -> (fungsi, simbol) agar mudah dipakai UI dan diuji.
OPERATIONS = {
    "add": (add, "+"),
    "subtract": (subtract, "-"),
    "multiply": (multiply, "x"),
    "divide": (divide, "/"),
}


def compute(a, b, op):
    """Hitung `a op b`. `op` adalah salah satu kunci pada OPERATIONS."""
    if op not in OPERATIONS:
        raise ValueError(f"Operasi tidak dikenal: {op}")
    func, _symbol = OPERATIONS[op]
    return func(a, b)
