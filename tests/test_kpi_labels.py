from kpi_labels import GROUPS, describe, display_unit, group_rows


def test_static_names():
    assert describe("Acelerador_Pleno_Pct") == ("Acelerador e freio", "Acelerador pleno")
    assert describe("G_Longitudinal_Neg_P99") == ("Dinâmica", "G de frenagem (p99)")


def test_dynamic_names():
    assert describe("Tempo_Marcha_2") == ("Marchas", "Tempo em 2ª marcha")
    assert describe("Tempo_Marcha_N_Pct") == ("Marchas", "Fração do tempo em neutro")
    assert describe("RPM_Hist_8000_9000_Pct") == ("Motor", "Tempo entre 8.000 e 9.000 rpm")
    assert describe("Pressao_Oleo_Min_RPM_10000_12000") == (
        "Motor", "Pressão de óleo mínima, 10.000 a 12.000 rpm")
    assert describe("Lambda_Carga_Alta_P10") == ("Motor", "Lambda em carga alta (p10)")
    assert describe("Tempo_0_75m_Melhor") == ("Arrancada", "Melhor tempo em 75 m")
    assert describe("Tempo_0_100kmh_Melhor") == ("Arrancada", "Melhor 0 a 100 km/h")


def test_unknown_name_goes_to_outros():
    assert describe("Algo_Novo_KPI") == ("Outros", "Algo Novo KPI")


def test_display_unit():
    assert display_unit("C") == "°C"
    assert display_unit("km/h") == "km/h"


def test_group_rows_keeps_group_order_and_extra_columns():
    rows = [("Velocidade_Max", "98", "km/h"), ("Acelerador_Pleno_Pct", "40", "%"),
            ("Temp_Motor_Pico", "96", "C"), ("Velocidade_Media", "46", "km/h")]
    out = group_rows(rows)
    assert [g for g, _ in out] == ["Acelerador e freio", "Motor", "Dinâmica"]
    assert out[1][1] == [("Temperatura do motor (pico)", "96", "°C")]
    assert out[2][1] == [("Velocidade máxima", "98", "km/h"), ("Velocidade média", "46", "km/h")]
    cmp_rows = [("Velocidade_Max", "98", "km/h", "100", "2", "+2.0%")]
    assert group_rows(cmp_rows) == [("Dinâmica", [("Velocidade máxima", "98", "km/h", "100", "2", "+2.0%")])]
    assert group_rows([]) == []
    assert GROUPS[-1] == "Outros"
