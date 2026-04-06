"""
Реализации формул из C# Addins (ISetupPrecisionFormula.Calculate).
Вход: список float в порядке параметров схемы.
"""
import math

from . import math_ex as mx


def _expect(v: list[float], n: int) -> None:
    if len(v) != n:
        raise ValueError("Передано неверное количество параметров.")


# --- Setup 1 ---
def s1_a(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


def s1_b(v: list[float]) -> float:
    _expect(v, 3)
    h, gamma, alpha = v[0], v[1], v[2]
    if alpha == 90:
        return 0.0
    return h * mx.tan_angle(gamma)


def s1_c(v: list[float]) -> float:
    _expect(v, 1)
    return v[0]


def s1_k(v: list[float]) -> float:
    _expect(v, 1)
    return v[0]


# --- Setup 2 ---
def s2_h1(v: list[float]) -> float:
    _expect(v, 3)
    delta_d, alpha, beta = v[0], v[1], v[2]
    if beta >= alpha and beta <= 90:
        return 0.5 * delta_d * (mx.sin_angle(beta) / mx.sin_angle(alpha) - 1)
    if beta >= 0 and beta <= alpha:
        return 0.5 * delta_d * (1 - mx.sin_angle(beta) / mx.sin_angle(alpha))
    raise ValueError("Неверные параметры.")


def s2_h2(v: list[float]) -> float:
    _expect(v, 3)
    delta_d, alpha, beta = v[0], v[1], v[2]
    return 0.5 * delta_d * (mx.sin_angle(beta) / mx.sin_angle(alpha) + 1)


def s2_h3(v: list[float]) -> float:
    _expect(v, 3)
    delta_d, alpha, beta = v[0], v[1], v[2]
    return 0.5 * delta_d * mx.sin_angle(beta) / mx.sin_angle(alpha)


# --- Setup 3 ---
def s3_h1(v: list[float]) -> float:
    _expect(v, 2)
    delta_d, alpha = v[0], v[1]
    return 0.5 * delta_d * (1 / mx.sin_angle(alpha) - 1)


def s3_h2(v: list[float]) -> float:
    _expect(v, 2)
    delta_d, alpha = v[0], v[1]
    return 0.5 * delta_d * (1 / mx.sin_angle(alpha) + 1)


def s3_h3(v: list[float]) -> float:
    _expect(v, 2)
    delta_d, alpha = v[0], v[1]
    return 0.5 * delta_d * (1 / mx.sin_angle(alpha))


# --- Setup 4 ---
def s4_h1(v: list[float]) -> float:
    _expect(v, 1)
    return 0.5 * v[0]


def s4_h2(v: list[float]) -> float:
    _expect(v, 1)
    return 0.5 * v[0]


def s4_h3(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


# --- Setup 5 ---
def s5_h1(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


def s5_h2(v: list[float]) -> float:
    _expect(v, 1)
    return v[0]


def s5_l(v: list[float]) -> float:
    _expect(v, 1)
    return 0.5 * v[0]


# --- Setup 6 ---
def s6_h1(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


def s6_h2(v: list[float]) -> float:
    _expect(v, 1)
    return v[0]


def s6_h3(v: list[float]) -> float:
    _expect(v, 1)
    return 0.5 * v[0]


# --- Setup 7 (AFormula + H1/H2/H3) ---
def s7_a(v: list[float]) -> float:
    _expect(v, 4)
    delta_d, r, d_min, l = v[0], v[1], v[2], v[3]
    t1 = (r + 0.5 * d_min + 0.5 * delta_d**2) ** 2 - 0.5 * l**2
    t2 = (r + 0.5 * d_min) ** 2 - 0.25 * l**2
    return math.sqrt(t1) - math.sqrt(t2)


def s7_h1(v: list[float]) -> float:
    a = s7_a(v)
    return a - 0.5 * v[0]


def s7_h2(v: list[float]) -> float:
    a = s7_a(v)
    return a + 0.5 * v[0]


def s7_h3(v: list[float]) -> float:
    return s7_a(v)


# --- Setup 8 ---
def s8_h(v: list[float]) -> float:
    _expect(v, 4)
    delta_d, alpha, h, big_d = v[0], v[1], v[2], v[3]
    if h > 0.5 * big_d:
        return 0.5 * delta_d * (1 / mx.sin_angle(alpha) - 1)
    if h == 0.5 * big_d:
        return 0.5 * delta_d * (1 / mx.sin_angle(alpha))
    return 0.5 * delta_d * (1 / mx.sin_angle(alpha) + 1)


# --- Setup 9 ---
def s9_h(v: list[float]) -> float:
    _expect(v, 1)
    return 0.5 * v[0]


# --- Setup 10 ---
def s10_e(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


# --- Setup 11 ---
def s11_h1h2(v: list[float]) -> float:
    _expect(v, 6)
    delta_d, e, es1, ei1, es2, ei2 = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    delta = ei1 - es2
    return 0.5 * delta_d + 2.0 * e + delta1 + delta2 + 2.0 * delta


def s11_h3(v: list[float]) -> float:
    _expect(v, 5)
    e, es1, ei1, es2, ei2 = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    delta = ei1 - es2
    return 2.0 * e + delta1 + delta2 + 2.0 * delta


def s11_h4(v: list[float]) -> float:
    _expect(v, 4)
    es1, ei1, es2, ei2 = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    delta = ei1 - es2
    return delta1 + delta2 + 2.0 * delta


# --- Setup 12 ---
def s12_h1h2(v: list[float]) -> float:
    _expect(v, 4)
    delta_d, e, es2, ei2 = v
    delta2 = es2 - ei2
    return 0.5 * delta_d + 2.0 * e + 0.5 * delta2


def s12_h3(v: list[float]) -> float:
    _expect(v, 5)
    e, es1, ei1, es2, ei2 = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    return 2.0 * e + 0.5 * delta1 + 0.5 * delta2


def s12_h4(v: list[float]) -> float:
    _expect(v, 4)
    es1, ei1, es2, ei2 = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    return 0.5 * delta1 + 0.5 * delta2


# --- Setup 13 ---
def s13_h1h2(v: list[float]) -> float:
    _expect(v, 2)
    delta_d, e = v
    return 0.5 * delta_d + 2.0 * e


def s13_h3(v: list[float]) -> float:
    _expect(v, 1)
    return 2.0 * v[0]


def s13_h4(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


# --- Setup 14 ---
def s14_h1h2(v: list[float]) -> float:
    _expect(v, 8)
    delta_d, e, es1, ei1, es2, ei2, alpha, llen = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    delta = ei1 - es2
    return (
        0.5 * delta_d
        + 2.0 * e
        + delta1
        + delta2
        + 2.0 * delta
        - 2 * llen * mx.tan_angle(alpha)
    )


# --- Setup 15 ---
def s15_h1h2(v: list[float]) -> float:
    _expect(v, 6)
    delta_d, e, es2, ei2, alpha, llen = v
    delta2 = es2 - ei2
    return 0.5 * delta_d + 2.0 * e + 0.5 * delta2 + llen * mx.tan_angle(alpha)


# --- Setup 16 ---
def s16_l1(v: list[float]) -> float:
    _expect(v, 3)
    deltal, r, gamma = v
    return deltal + 2 * r * mx.tan_angle(gamma)


# --- Setup 17 ---
def s17_l1(v: list[float]) -> float:
    _expect(v, 2)
    return v[0] + v[1]


def s17_l2l3(v: list[float]) -> float:
    _expect(v, 2)
    deltad, alpha = v
    return (0.5 * deltad) / mx.tan_angle(alpha)


def s17_l4(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


# --- Setup 18 ---
def s18_l1(v: list[float]) -> float:
    _expect(v, 1)
    return v[0]


def s18_l2l3l4(_v: list[float]) -> float:
    _expect(_v, 0)
    return 0.0


# --- Setup 19 ---
def s19_h1(v: list[float]) -> float:
    _expect(v, 4)
    es1, ei1, es2, ei2 = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    delta = ei1 - es2
    return 2.0 * delta + delta1 + delta2


def s19_h2(v: list[float]) -> float:
    _expect(v, 6)
    es1, ei1, es2, ei2, l1, l = v
    delta1 = es1 - ei1
    delta2 = es2 - ei2
    delta = ei1 - es2
    base = 2.0 * delta + delta1 + delta2
    return (base * (2.0 * l1 + l)) / l
