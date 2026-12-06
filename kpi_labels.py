"""Nomes legíveis e grupos dos KPIs para a tabela da interface. Sem dependência do Flet.

Os nomes internos (ex.: "Acelerador_Pleno_Pct") continuam sendo os do CSV/JSON
exportado; aqui só muda o que aparece na tela.
"""

import re

GROUPS = ("Acelerador e freio", "Marchas", "Motor", "Dinâmica", "Arrancada",
          "Elétrica e combustível", "Outros")

_STATIC = {
    # Acelerador e freio
    "Acelerador_Pleno_Pct": ("Acelerador e freio", "Acelerador pleno"),
    "Acelerador_Parcial_Pct": ("Acelerador e freio", "Acelerador parcial"),
    "Acelerador_Zero_Pct": ("Acelerador e freio", "Acelerador fechado"),
    "Taxa_Aplicacao_Acelerador_Mediana": ("Acelerador e freio", "Taxa de aplicação do acelerador (mediana)"),
    "Taxa_Aplicacao_Acelerador_P90": ("Acelerador e freio", "Taxa de aplicação do acelerador (p90)"),
    "Sobreposicao_Freio_Acelerador_Pct": ("Acelerador e freio", "Freio e acelerador juntos"),
    "Frenagens_Numero": ("Acelerador e freio", "Frenagens"),
    "Frenagem_Pico_Max": ("Acelerador e freio", "Pico de pressão de freio (máximo)"),
    "Frenagem_Pico_Medio": ("Acelerador e freio", "Pico de pressão de freio (médio)"),
    "Frenagem_Duracao_Media": ("Acelerador e freio", "Duração média da frenagem"),
    "Frenagem_Balanco_Medio_Pct": ("Acelerador e freio", "Balanço de freio médio"),
    # Marchas
    "Trocas_Numero": ("Marchas", "Trocas de marcha"),
    "Trocas_Subida": ("Marchas", "Subidas de marcha"),
    "Trocas_Reducao": ("Marchas", "Reduções de marcha"),
    "RPM_Troca_Subida_Media": ("Marchas", "RPM médio na subida"),
    "RPM_Troca_Subida_Max": ("Marchas", "RPM máximo na subida"),
    "RPM_Troca_Reducao_Media": ("Marchas", "RPM médio na redução"),
    "RPM_Troca_Reducao_Max": ("Marchas", "RPM máximo na redução"),
    # Motor
    "Temp_Motor_Pico": ("Motor", "Temperatura do motor (pico)"),
    "Temp_Motor_Tempo_Acima_Limite": ("Motor", "Tempo acima do limite de temperatura"),
    "Pressao_Oleo_Min_Acima_Lenta": ("Motor", "Pressão de óleo mínima (acima da lenta)"),
    "Tempo_Carga_Alta": ("Motor", "Tempo em carga alta"),
    "Lambda_Carga_Alta_Pobre_Pct": ("Motor", "Carga alta com mistura pobre"),
    # Dinâmica
    "Velocidade_Max": ("Dinâmica", "Velocidade máxima"),
    "Velocidade_Media": ("Dinâmica", "Velocidade média"),
    "Velocidade_Media_Movimento": ("Dinâmica", "Velocidade média em movimento"),
    "G_Lateral_P99": ("Dinâmica", "G lateral (p99)"),
    "G_Longitudinal_Pos_P99": ("Dinâmica", "G de aceleração (p99)"),
    "G_Longitudinal_Neg_P99": ("Dinâmica", "G de frenagem (p99)"),
    "G_Combinado_P99": ("Dinâmica", "G combinado (p99)"),
    "Uso_Circulo_GG_Medio_Pct": ("Dinâmica", "Uso médio do círculo G"),
    "Tempo_Acima_80pct_GG_Pct": ("Dinâmica", "Tempo acima de 80% do círculo G"),
    "Yaw_Rate_P99": ("Dinâmica", "Taxa de guinada (p99)"),
    # Arrancada
    "Arrancadas_Numero": ("Arrancada", "Arrancadas"),
    # Elétrica e combustível
    "Tensao_Bateria_Min": ("Elétrica e combustível", "Tensão da bateria (mínima)"),
    "Tensao_Bateria_Mediana": ("Elétrica e combustível", "Tensão da bateria (mediana)"),
    "Tensao_Bateria_Queda_Max": ("Elétrica e combustível", "Maior queda de tensão"),
    "Consumo_Combustivel": ("Elétrica e combustível", "Consumo de combustível"),
    "Consumo_Total_Estimado": ("Elétrica e combustível", "Consumo total estimado"),
    "Consumo_R2": ("Elétrica e combustível", "Qualidade do ajuste de consumo (R²)"),
    "Consumo_Desvio_Residuos": ("Elétrica e combustível", "Desvio do ajuste de consumo"),
}


def _n(text: str) -> str:
    """'8000' -> '8.000' (milhar com ponto); outros números ficam como estão."""
    try:
        v = float(text)
    except ValueError:
        return text
    return f"{v:,.0f}".replace(",", ".") if v == int(v) else f"{v:g}".replace(".", ",")


def _gear(g: str) -> str:
    return "neutro" if g.upper() == "N" else f"{g}ª marcha"


_PATTERNS = [
    (re.compile(r"^Tempo_Marcha_(\w+?)_Pct$"), lambda m: ("Marchas", f"Fração do tempo em {_gear(m[1])}")),
    (re.compile(r"^Tempo_Marcha_(\w+)$"), lambda m: ("Marchas", f"Tempo em {_gear(m[1])}")),
    (re.compile(r"^RPM_Hist_([\d.]+)_([\d.]+)_Pct$"),
     lambda m: ("Motor", f"Tempo entre {_n(m[1])} e {_n(m[2])} rpm")),
    (re.compile(r"^Pressao_Oleo_Min_RPM_([\d.]+)_([\d.]+)$"),
     lambda m: ("Motor", f"Pressão de óleo mínima, {_n(m[1])} a {_n(m[2])} rpm")),
    (re.compile(r"^Lambda_Carga_Alta_P(\d+)$"), lambda m: ("Motor", f"Lambda em carga alta (p{m[1]})")),
    (re.compile(r"^Tempo_0_([\d.]+)kmh_Melhor$"), lambda m: ("Arrancada", f"Melhor 0 a {_n(m[1])} km/h")),
    (re.compile(r"^Tempo_0_([\d.]+)m_Melhor$"), lambda m: ("Arrancada", f"Melhor tempo em {_n(m[1])} m")),
    (re.compile(r"^Velocidade_([\d.]+)m_Melhor$"),
     lambda m: ("Arrancada", f"Melhor velocidade aos {_n(m[1])} m")),
]

_UNITS = {"C": "°C"}


def describe(name: str) -> tuple:
    """Nome interno do KPI -> (grupo, nome legível). Desconhecido vai para "Outros"."""
    if name in _STATIC:
        return _STATIC[name]
    for pattern, build in _PATTERNS:
        m = pattern.match(name)
        if m:
            return build(m)
    return "Outros", name.replace("_", " ")


def display_unit(unit: str) -> str:
    return _UNITS.get(unit, unit)


def group_rows(rows: list) -> list:
    """Linhas de kpi_table_rows -> [(grupo, [linhas com nome legível e unidade exibida])].

    Grupos na ordem de GROUPS; dentro do grupo, a ordem original. A unidade é a
    3ª coluna nos dois formatos da tabela (com e sem comparação).
    """
    buckets = {g: [] for g in GROUPS}
    for r in rows:
        group, label = describe(r[0])
        buckets[group].append((label, r[1], display_unit(r[2])) + tuple(r[3:]))
    return [(g, buckets[g]) for g in GROUPS if buckets[g]]
