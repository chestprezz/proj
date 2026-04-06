"""
Каталог схем базирования (аналог загрузки ISetupTypeAddin + SetupType).
Порядок — по полю position, как в оригинале.
"""
from dataclasses import dataclass
from typing import Callable

from . import formula_impl as F


@dataclass(frozen=True)
class VariantDef:
    slug: str
    label: str
    formula_image: str
    param_keys: tuple[str, ...]
    calculate: Callable[[list[float]], float]


@dataclass(frozen=True)
class SetupTypeDef:
    position: int
    setup_key: str
    name: str
    description: str
    schema_image: str
    variants: tuple[VariantDef, ...]


def _v(
    slug: str,
    label: str,
    img: str,
    keys: tuple[str, ...],
    calc: Callable[[list[float]], float],
) -> VariantDef:
    return VariantDef(
        slug=slug,
        label=label,
        formula_image=img,
        param_keys=keys,
        calculate=calc,
    )


SETUP_TYPES: tuple[SetupTypeDef, ...] = (
    SetupTypeDef(
        1,
        "Setup1",
        "Базирование по двум плоскостям (обработка отступа)",
        "Обработка отступа",
        "Setup1.png",
        (
            # _v("a", "A", "Setup1.A.png", (), F.s1_a),
            _v("b", "B", "Setup1.B.png", ("h", "gamma", "alpha"), F.s1_b),
            _v("c", "C", "Setup1.C.png", ("delta_H",), F.s1_c),
            _v("k", "K", "Setup1.K.png", ("delta_E",), F.s1_k),
        ),
    ),
    SetupTypeDef(
        2,
        "Setup2",
        "Базирование по наружной цилиндрической поверхности (в призме при обработке проскости или паза)",
        "Базирование в призме при обработке проскости или паза",
        "Setup2.png",
        (
            _v("h1", "H_1", "Setup2.H1.png", ("delta_D", "alpha", "beta"), F.s2_h1),
            _v("h2", "H_2", "Setup2.H2.png", ("delta_D", "alpha", "beta"), F.s2_h2),
            _v("h3", "H_3", "Setup2.H3.png", ("delta_D", "alpha", "beta"), F.s2_h3),
        ),
    ),
    SetupTypeDef(
        3,
        "Setup3",
        "Базирование по наружной цилиндрической поверхности (в призме при обработке проскости или паза при β = 90˚)",
        "Базирование в призме при обработке проскости или паза при β = 90˚",
        "Setup3.png",
        (
            _v("h1", "H_1", "Setup3.H1.png", ("delta_D", "alpha"), F.s3_h1),
            _v("h2", "H_2", "Setup3.H2.png", ("delta_D", "alpha"), F.s3_h2),
            _v("h3", "H_3", "Setup3.H3.png", ("delta_D", "alpha"), F.s3_h3),
        ),
    ),
    SetupTypeDef(
        4,
        "Setup4",
        "Базирование по наружной цилиндрической поверхности (в призме при обработке проскости или паза при β = 0˚)",
        "Базирование в призме при обработке проскости или паза при β = 0˚",
        "Setup4.png",
        (
            _v("h1", "H_1", "Setup4.H1.png", ("delta_D",), F.s4_h1),
            _v("h2", "H_2", "Setup4.H2.png", ("delta_D",), F.s4_h2),
            #  _v("h3", "H_3", "Setup4.H3.png", (), F.s4_h3),
        ),
    ),
    SetupTypeDef(
        5,
        "Setup5",
        "Базирование по наружной цилиндрической поверхности (в призме при обработке проскости или паза при β = 0˚)",
        "Базирование в призме при обработке проскости или паза при β = 0˚",
        "Setup5.png",
        (
            _v("l", "l", "Setup5.l.png", ("delta_D",), F.s5_l),
            # _v("h1", "H_1", "Setup5.H1.png", (), F.s5_h1),
            _v("h2", "H_2", "Setup5.H2.png", ("delta_D",), F.s5_h2),
        ),
    ),
    SetupTypeDef(
        6,
        "Setup6",
        "Базирование по наружной цилиндрической поверхности (при 2α = 180˚ и зажиме призмой)",
        "При 2α = 180˚ и зажиме призмой",
        "Setup6.png",
        (
            #  _v("h1", "H_1", "Setup6.H1.png", (), F.s6_h1),
            _v("h2", "H_2", "Setup6.H2.png", ("delta_D",), F.s6_h2),
            _v("h3", "H_3", "Setup6.H3.png", ("delta_D",), F.s6_h3),
        ),
    ),
    SetupTypeDef(
        7,
        "Setup7",
        "Базирование по наружной цилиндрической поверхности (призма выполнена со сферическими опорами)",
        "Призма выполнена со сферическими опорами",
        "Setup7.png",
        (
            _v("h1", "H_1", "Setup7.H1.png", ("delta_D", "r", "D_min", "L"), F.s7_h1),
            _v("h2", "H_2", "Setup7.H2.png", ("delta_D", "r", "D_min", "L"), F.s7_h2),
            _v("h3", "H_3", "Setup7.H3.png", ("delta_D", "r", "D_min", "L"), F.s7_h3),
        ),
    ),
    SetupTypeDef(
        8,
        "Setup8",
        "Базирование по наружной цилиндрической поверхности (в призме при сверлении отверстий по контуру)",
        "В призме при сверлении отверстий по контуру",
        "Setup8.png",
        (_v("h", "h", "Setup8.h.png", ("delta_D", "alpha", "h", "D"), F.s8_h),),
    ),
    SetupTypeDef(
        9,
        "Setup9",
        "Базирование по наружной цилиндрической поверхности (в призме при сверлении отверстий по контуру при 2α = 180˚ и зажиме призмой)",
        "В призме при сверлении отверстий по контуру при 2α = 180˚ и зажиме призмой",
        "Setup9.png",
        (_v("h", "h", "Setup9.h.png", ("delta_D",), F.s9_h),),
    ),
    # SetupTypeDef(
    #     10,
    #     "Setup10",
    #     "Базирование по наружной цилиндрической поверхности",
    #     "При использовании самоцентрирующих призм",
    #     "Setup10.png",
    #     (_v("e", "e", "Setup10.e.png", (), F.s10_e),),
    # ),
    SetupTypeDef(
        10,
        "Setup11",
        "Базирование по отверстию (на палец с зазором при обработке проскости или паза)",
        "На палец установочный цилиндрический (оправку) с зазором при обработке проскости или паза",
        "Setup11.png",
        (
            _v(
                "h1h2",
                "H_1; H_2",
                "Setup11.H1H2.png",
                ("delta_D", "e", "ES_1", "EI_1", "ES_2", "EI_2"),
                F.s11_h1h2,
            ),
            _v("h3", "H_3", "Setup11.H3.png", ("e", "ES_1", "EI_1", "ES_2", "EI_2"), F.s11_h3),
            _v("h4", "H_4", "Setup11.H4.png", ("ES_1", "EI_1", "ES_2", "EI_2"), F.s11_h4),
        ),
    ),
    SetupTypeDef(
        11,
        "Setup12",
        "Базирование по отверстию (на палец с зазором при обработке проскости или паза с односторонним прижатием заготовки)",
        "На палец установочный цилиндрический (оправку) с зазором при обработке проскости или паза (с односторонним прижатием заготовки)",
        "Setup12.png",
        (
            _v("h1h2", "H_1; H_2", "Setup12.H1H2.png", ("delta_D", "e", "ES_2", "EI_2"), F.s12_h1h2),
            _v("h3", "H_3", "Setup12.H3.png", ("e", "ES_1", "EI_1", "ES_2", "EI_2"), F.s12_h3),
            _v("h4", "H_4", "Setup12.H4.png", ("ES_1", "EI_1", "ES_2", "EI_2"), F.s12_h4),
        ),
    ),
    SetupTypeDef(
        12,
        "Setup13",
        "Базирование по отверстию (на палец с натягом или на разжимную оправку)",
        "На палец установочный цилиндрический (оправку) с натягом или на разжимную оправку",
        "Setup13.png",
        (
            _v("h1h2", "H_1; H_2", "Setup13.H1H2.png", ("delta_D", "e"), F.s13_h1h2),
            _v("h3", "H_3", "Setup13.H3.png", ("e",), F.s13_h3),
            #  _v("h4", "H_4", "Setup13.H4.png", (), F.s13_h4),
        ),
    ),
    SetupTypeDef(
        13,
        "Setup14",
        "Базирование по отверстию (на палец с зазором. Торец заготовки не перпендикулярен оси базового отверстия)",
        "На палец установочный цилиндрический (оправку) с зазором. Торец заготовки не перпендикулярен оси базового отверстия",
        "Setup14.png",
        (
            _v(
                "h1h2",
                "H_1; H_2",
                "Setup14.H1H2.png",
                ("delta_D", "e", "ES_1", "EI_1", "ES_2", "EI_2", "alpha", "l"),
                F.s14_h1h2,
            ),
        ),
    ),
    SetupTypeDef(
        14,
        "Setup15",
        "Базирование по отверстию (на палец с зазором с односторонним прижатием заготовки. Торец заготовки не перпендикулярен оси базового отверстия)",
        "На палец установочный цилиндрический (оправку) с зазором (с односторонним прижатием заготовки). Торец заготовки не перпендикулярен оси базового отверстия.",
        "Setup15.png",
        (
            _v(
                "h1h2",
                "H_1; H_2",
                "Setup15.H1H2.png",
                ("delta_D", "e", "ES_2", "EI_2", "alpha", "l"),
                F.s15_h1h2,
            ),
        ),
    ),
    SetupTypeDef(
        15,
        "Setup16",
        "Базирование по отверстию (Без зазора. Торец заготовки не перпендикулярен оси базового отверстия)",
        "На палец установочный цилиндрический (оправку) без зазора. Торец заготовки не перпендикулярен оси базового отверстия",
        "Setup16.png",
        (_v("l1", "L_1", "Setup16.L1.png", ("delta_l", "r", "gamma"), F.s16_l1),),
    ),
    SetupTypeDef(
        16,
        "Setup17",
        "Базирование по центровым гнездам (на жесткий передний центр)",
        "На жесткий передний центр",
        "Setup17.png",
        (
            _v("l1", "L_1", "Setup17.L1.png", ("delta_L", "Delta_mu"), F.s17_l1),
            _v("l2l3", "L_2; L_3", "Setup17.L2L3.png", ("delta_d", "alpha"), F.s17_l2l3),
            #  _v("l4", "L_4", "Setup17.L4.png", (), F.s17_l4),
        ),
    ),
    SetupTypeDef(
        17,
        "Setup18",
        "Базирование по центровым гнездам (с использованием плавающего переднего центра)",
        "С использованием плавающего переднего центра",
        "Setup18.png",
        (
            _v("l1", "L_1", "Setup18.L1.png", ("delta_L",), F.s18_l1),
            # _v("l2l3l4", "L_2; L_3; L_4", "Setup18.L2L3L4.png", (), F.s18_l2l3l4),
        ),
    ),
    SetupTypeDef(
        18,
        "Setup19",
        "Базирование по двум отверстиям (на пальцах при обработке верхней поверхности)",
        "На пальцах при обработке верхней поверхности",
        "Setup19.png",
        (
            _v("h1", "h_1", "Setup19.h1.png", ("ES_1", "EI_1", "ES_2", "EI_2"), F.s19_h1),
            _v(
                "h2",
                "h_2",
                "Setup19.h2.png",
                ("ES_1", "EI_1", "ES_2", "EI_2", "l_1", "l"),
                F.s19_h2,
            ),
        ),
    ),
)


def get_by_position(pos: int) -> SetupTypeDef | None:
    for s in SETUP_TYPES:
        if s.position == pos:
            return s
    return None


def get_variant(setup: SetupTypeDef, slug: str) -> VariantDef | None:
    for v in setup.variants:
        if v.slug == slug:
            return v
    return None
