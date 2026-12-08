"""Tests for app/delta.py and the hub entry."""
from app.delta import add, mul, neg
from app.hub import FEATURES


# --- add ---
def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, -4) == -5


# --- mul ---
def test_mul_positive():
    assert mul(3, 4) == 12


def test_mul_zero():
    assert mul(7, 0) == 0


# --- neg ---
def test_neg_positive():
    assert neg(5) == -5


def test_neg_negative():
    assert neg(-3) == 3


# --- hub entry ---
def test_hub_contains_delta():
    assert "delta" in FEATURES
