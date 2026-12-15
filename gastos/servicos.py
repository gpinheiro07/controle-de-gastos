import csv
import logging
from datetime import date

from gastos.modelos import Gasto


logger = logging.getLogger(__name__)


def carregar_gastos(caminho: str) -> list[Gasto]:
    gastos: list[Gasto] = []
    try:
        with open(caminho, newline="", encoding="utf-8") as arquivo:
            for descricao, valor, categoria, data in csv.reader(arquivo):
                gastos.append(Gasto(descricao, int(valor), categoria, date.fromisoformat(data)))
    except FileNotFoundError:
        logger.info(f"{caminho} ainda não existe; nenhum gasto registrado")
        logger.debug(f"{len(gastos)} gasto(s) lido(s) de {caminho}")
    return gastos


def salvar_gasto(caminho: str, gasto: Gasto) -> None:
    with open(caminho, "a", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerow([gasto.descricao, gasto.valor_centavos, gasto.categoria, gasto.data.isoformat()])
    logger.debug(f"Gasto salvo em {caminho}")


def total_geral(gastos: list[Gasto]) -> int:
    total = 0
    for gasto in gastos:
        total += gasto.valor_centavos
    return total


def total_por_categoria(gastos: list[Gasto]) -> dict[str, int]:
    totais: dict[str, int] = {}
    for gasto in gastos:
        totais[gasto.categoria] = totais.get(gasto.categoria, 0) + gasto.valor_centavos
    return totais


def filtrar_por_categoria(gastos: list[Gasto], categoria: str) -> list[Gasto]:
    return [gasto for gasto in gastos if gasto.categoria == categoria]


def filtrar_por_mes(gastos: list[Gasto], ano: int, mes: int) -> list[Gasto]:
    return [gasto for gasto in gastos if gasto.data.year == ano and gasto.data.month == mes]


