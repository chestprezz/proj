import math

from django.http import Http404
from django.shortcuts import render

from .detail_error import check_using_capability, compute_setup_precision, parse_float
from .param_catalog import resolve_fields
from .registry import SETUP_TYPES, get_by_position, get_variant


def index(request):
    return render(
        request,
        "calculator/index.html",
        {"setups": SETUP_TYPES},
    )


def setup_detail(request, position: int, variant_slug: str | None = None):
    st = get_by_position(position)
    if st is None:
        raise Http404("Схема не найдена")
    variant = None
    if variant_slug:
        variant = get_variant(st, variant_slug)
        if variant is None:
            raise Http404("Вариант не найден")
    elif st.variants:
        variant = st.variants[0]

    fields = resolve_fields(variant.param_keys) if variant else []
    error_msg = None
    result = None
    basing_rounded = None
    raw: dict[str, str] = {}

    if request.method == "POST" and variant:
        raw = {}
        values: list[float] = []
        try:
            for f in fields:
                key = f"param_{f.key}"
                raw[f.key] = request.POST.get(key, "")
                values.append(parse_float(raw[f.key]))
            ans = variant.calculate(values)
            if math.isnan(ans):
                error_msg = (
                    "Ошибка: невозможно вычислить значение. "
                    "Проверьте правильность введенных данных"
                )
            else:
                basing_rounded = round(ans, 3)
                result = f"= {basing_rounded:.3f}"
        except (ValueError, ArithmeticError) as e:
            error_msg = str(e) if str(e) else "Неверные данные"

    return render(
        request,
        "calculator/setup_detail.html",
        {
            "setup": st,
            "variant": variant,
            "all_variants": st.variants,
            "fields": fields,
            "raw_values": raw,
            "result": result,
            "error_msg": error_msg,
            "basing_error": basing_rounded,
        },
    )


def detail_error(request, position: int, variant_slug: str):
    st = get_by_position(position)
    if st is None:
        raise Http404("Схема не найдена")
    variant = get_variant(st, variant_slug)
    if variant is None:
        raise Http404("Вариант не найден")

    error_msg = None
    prec = None
    check = None
    basing_err = None
    fix_power = None
    size_limit = None

    if request.method == "POST":
        try:
            basing_err = parse_float(request.POST.get("basing_error", ""))
            fix_power = parse_float(request.POST.get("fix_power", ""))
            if basing_err < 0 or fix_power < 0:
                raise ValueError("Значения не могут быть отрицательными")
            prec = compute_setup_precision(basing_err, fix_power)
            if request.POST.get("action") == "check":
                size_limit = parse_float(request.POST.get("size_limit", ""))
                check = check_using_capability(prec.setup_error, size_limit)
        except (ValueError, ArithmeticError) as e:
            error_msg = str(e) if str(e) else "Неверные данные"

    return render(
        request,
        "calculator/detail_error.html",
        {
            "setup": st,
            "variant": variant,
            "error_msg": error_msg,
            "prec": prec,
            "check": check,
            "basing_err": basing_err,
            "fix_power": fix_power,
            "size_limit": size_limit,
        },
    )
