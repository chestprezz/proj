from dataclasses import dataclass


@dataclass(frozen=True)
class ParamField:
    """Один входной параметр формулы (аналог IParam / DoubleParam)."""

    key: str
    display_name: str
    description: str = ""


# Ключи совпадают с именами полей в формах (ASCII).
PARAMS: dict[str, ParamField] = {
    "delta_D": ParamField("delta_D", r"\delta_D", "Допуск на наружный диаметр заготовки"),
    "delta_E": ParamField("delta_E", r"\delta_E", ""),
    "delta_H": ParamField("delta_H", r"\delta_H", ""),
    "delta_L": ParamField("delta_L", r"\delta_L", ""),
    "delta_l": ParamField("delta_l", r"\delta_l", "Допуск на длину заготовки"),
    "delta_d": ParamField("delta_d", r"\delta_d", "Допуск на диаметр центрового гнезда"),
    "delta_3": ParamField("delta_3", r"\delta_3", ""),
    "ES_1": ParamField("ES_1", "ES_1", "Верхнее отклонение диаметра отверстия"),
    "EI_1": ParamField("EI_1", "EI_1", "Нижнее отклонение диаметра отверстия"),
    "ES_2": ParamField("ES_2", "ES_2", "Верхнее отклонение диаметра пальца"),
    "EI_2": ParamField("EI_2", "EI_2", "Нижнее отклонение диаметра пальца"),
    "h": ParamField("h", "h", ""),
    "l": ParamField("l", "l", ""),
    "l_1": ParamField("l_1", "l_1", ""),
    "Delta_mu": ParamField("Delta_mu", r"\Delta_\mu", "Погрешность глубины центрового гнезда"),
    "A": ParamField("A", "A", ""),
    "D_min": ParamField("D_min", r"D_{\min}", ""),
    "e": ParamField("e", "e", "Эксцентрицитет оси отверстий относительно наружной поверхности"),
    "D": ParamField("D", "D", ""),
    "L": ParamField("L", "L", "Расстояние между центрами опор"),
    "r": ParamField("r", "r", ""),
    "alpha": ParamField("alpha", r"\alpha", ""),
    "beta": ParamField("beta", r"\beta", ""),
    "gamma": ParamField("gamma", r"\gamma", ""),
}


def resolve_fields(keys: tuple[str, ...]) -> list[ParamField]:
    return [PARAMS[k] for k in keys]
