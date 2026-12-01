from unittest.mock import MagicMock

import admin.servicios.tasa as tasa


def test_actualizar_tasas_moneda_delega_tasas_disponibles(monkeypatch):
    tasas = {
        "obtener_tasa_bcv": 100.0,
        "obtener_tasa_usdt_ves": 120.0,
        "obtener_tasa_usdt_binance": 1.0,
        "obtener_tasa_paralelo": 110.0,
        "obtener_tasa_euro_usd": 1.1,
    }
    for funcion, valor in tasas.items():
        monkeypatch.setattr(tasa, funcion, lambda valor=valor: valor)

    modelo = MagicMock()
    modelo.actualizar_tasas_automaticas.return_value = 1

    assert tasa.actualizar_tasas_moneda(modelo) is True
    modelo.actualizar_tasas_automaticas.assert_called_once_with(
        tasa_bcv=100.0,
        tasa_usdt_ves=120.0,
        tasa_usdt_binance=1.0,
        tasa_paralelo=110.0,
        tasa_euro_usd=1.1,
    )


def test_actualizar_tasas_moneda_no_actualiza_sin_tasa_bcv(monkeypatch):
    monkeypatch.setattr(tasa, "obtener_tasa_bcv", lambda: 0.0)
    modelo = MagicMock()

    assert tasa.actualizar_tasas_moneda(modelo) is False
    modelo.actualizar_tasas_automaticas.assert_not_called()
