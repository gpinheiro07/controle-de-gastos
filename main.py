import logging
import os
from datetime import date
from gastos.modelos import Gasto, formatar_reais
from gastos.servicos import carregar_gastos, salvar_gasto, total_geral, total_por_categoria


logger = logging.getLogger(__name__)


def mostrar_menu() -> None:
    print()
    print("Controle de Gastos")
    print("1 - Adicionar gasto")
    print("2 - Listar gastos")
    print("3 - Total por categoria")
    print("0 - Sair")


def ler_valor() -> int:
    texto = input("Valor em centavos: ").strip()
    if not texto.isdigit():
        raise ValueError(f"Valor inválido: {texto}. Digite só números, em centavos, como 3550.")
    return int(texto)


def ler_data() -> date:
    texto = input("Data (AAAA-MM-DD, Enter para hoje): ").strip()
    if texto == "":
        return date.today()
    try:
        return date.fromisoformat(texto)
    except ValueError:
        raise ValueError(f"Data inválida: {texto}. Use o formato AAAA-MM-DD.")


def adicionar(caminho: str) -> None:
    try:
        descricao = input("Descrição: ")
        valor_centavos = ler_valor()
        categoria = input("Categoria: ")
        data = ler_data()
        gasto = Gasto(descricao, valor_centavos, categoria, data)
    except ValueError as erro:
        print(f"Erro: {erro}")
        return
    salvar_gasto(caminho, gasto)
    print(f"Gasto adicionado: {gasto.data} {gasto.descricao} {gasto.valor_formatado()} ({gasto.categoria})")


def listar(caminho: str) -> None:
    for gasto in carregar_gastos(caminho):
        print(f"{gasto.data} {gasto.descricao} {gasto.valor_formatado()} {gasto.categoria}")


def total(caminho: str) -> None:
    gastos = carregar_gastos(caminho)
    for categoria, valor in total_por_categoria(gastos).items():
        print(f"{categoria}: {formatar_reais(valor)}")
    print(f"Total geral: {formatar_reais(total_geral(gastos))}")


def main() -> None:
    logging.basicConfig(level=os.environ.get("LOG_LEVEL", "WARNING"))
    caminho = os.environ.get("GASTOS_ARQUIVO", "gastos.csv")
    logger.debug(f"Arquivo de dados: {caminho}")
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            adicionar(caminho)
        elif opcao == "2":
            listar(caminho)
        elif opcao == "3":
            total(caminho)
        elif opcao == "0":
            break
        else:
            print(f"Opção inválida: {opcao}")


if __name__ == "__main__":
    main()
