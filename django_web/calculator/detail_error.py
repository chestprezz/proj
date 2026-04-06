"""
Погрешность установки и проверка приспособления (логика DetailErrorForm.cs).
"""
import math
from dataclasses import dataclass


@dataclass
class SetupPrecisionResult:
    fix_power: float
    fixing_error: float
    device_error: float
    setup_error: float


@dataclass
class UsingCapabilityResult:
    size_limit: float
    is_ok: bool
    threshold: float
    conclusion: str


def parse_float(s: str) -> float:
    s = (s or "").strip().replace(",", ".")
    return float(s)


def compute_setup_precision(basing_error: float, fix_power: float) -> SetupPrecisionResult:
    err_fix = round(0.2 * basing_error + 0.0001 * math.sqrt(fix_power), 3)
    err_dev = round(0.3 * basing_error + 0.01, 3)
    err_detail = round(
        math.sqrt(basing_error**2 + err_fix**2 + err_dev**2),
        3,
    )
    return SetupPrecisionResult(
        fix_power=fix_power,
        fixing_error=err_fix,
        device_error=err_dev,
        setup_error=err_detail,
    )


def check_using_capability(setup_error: float, size_limit: float) -> UsingCapabilityResult:
    thr = round(size_limit / 3.0, 3)
    ok = setup_error <= thr
    if ok:
        conclusion = (
            "Приспособление пригодно для эксплуатации по точности изготовления детали"
        )
    else:
        conclusion = (
            "Приспособление НЕПРИГОДНО для эксплуатации по точности изготовления детали"
        )
    return UsingCapabilityResult(
        size_limit=size_limit,
        is_ok=ok,
        threshold=thr,
        conclusion=conclusion,
    )
