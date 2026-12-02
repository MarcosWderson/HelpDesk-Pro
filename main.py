"""Menu de terminal do HelpDesk Pro."""
from dataclasses import asdict
from pathlib import Path

from helpdesk import HelpDesk


MENU = """
1. Cadastrar chamado
2. Consultar chamado
3. Atualizar chamado
4. Excluir chamado
5. Listar chamados
6. Atender próximo chamado
7. Mostrar histórico
0. Sair
"""


def mostrar(chamado):
    campos = asdict(chamado)
    for nome, valor in campos.items():
        print(f"{nome.capitalize()}: {valor}")
    print()


def ler_id():
    return int(input("ID do chamado: "))


def atualizar(sistema):
    chamado_id = ler_id()
    mostrar(sistema.consultar(chamado_id))
    campos = {
        "titulo": "Título",
        "descricao": "Descrição",
        "prioridade": "Prioridade (alta, media, baixa)",
        "tecnico": "Técnico",
        "status": "Status (aberto, em andamento, resolvido)",
    }
    print("Escolha um campo. Para remover o técnico, deixe o novo valor vazio.")
    for numero, rotulo in enumerate(campos.values(), 1):
        print(f"{numero}. {rotulo}")
    escolha = int(input("Campo: "))
    if not 1 <= escolha <= len(campos):
        raise ValueError("Campo inválido.")
    campo = list(campos)[escolha - 1]
    valor = input(f"{campos[campo]}: ").strip()
    mostrar(sistema.atualizar(chamado_id, **{campo: valor}))


def main():
    arquivo = Path("dados.json")
    try:
        sistema = HelpDesk.carregar(arquivo)
    except (OSError, ValueError, KeyError, TypeError) as erro:
        print(f"Erro ao carregar os dados: {erro}")
        return 1

    while True:
        print(MENU)
        try:
            opcao = input("Opção: ").strip()
            if opcao == "0":
                sistema.salvar(arquivo)
                return 0
            if opcao == "1":
                mostrar(sistema.registrar(
                    input("Solicitante: "), input("Título: "), input("Descrição: "),
                    input("Prioridade (alta, media, baixa): "),
                ))
            elif opcao == "2":
                mostrar(sistema.consultar(ler_id()))
            elif opcao == "3":
                atualizar(sistema)
            elif opcao == "4":
                sistema.excluir(ler_id())
                print("Chamado excluído.")
            elif opcao == "5":
                criterio = input("Ordenar por id, prioridade ou titulo [id]: ").strip()
                chamados = sistema.listar(criterio.lower() or "id")
                if not chamados:
                    print("Nenhum chamado cadastrado.")
                for chamado in chamados:
                    mostrar(chamado)
            elif opcao == "6":
                mostrar(sistema.proximo_atendimento())
            elif opcao == "7":
                if not sistema.historico:
                    print("Nenhum evento registrado.")
                for evento in sistema.historico:
                    print(f"{evento['data']} | #{evento['id']} | {evento['acao']}")
            else:
                raise ValueError("Opção inválida.")
            if opcao in {"1", "3", "4", "6"}:
                sistema.salvar(arquivo)
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        except (ValueError, LookupError, OSError) as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    raise SystemExit(main())
