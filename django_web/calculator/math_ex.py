"""Углы в градусах, как в C# SetupPrecision.Core.Math.MathEx."""
import math


def sin_angle(deg: float) -> float:
    return math.sin(deg * math.pi / 180.0)


def cos_angle(deg: float) -> float:
    return math.cos(deg * math.pi / 180.0)


def tan_angle(deg: float) -> float:
    return math.tan(deg * math.pi / 180.0)
