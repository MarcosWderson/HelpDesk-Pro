from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from helpdesk import HelpDesk


class HelpDeskTest(unittest.TestCase):
    def setUp(self):
        self.sistema = HelpDesk()

    def cadastrar(self, prioridade="media"):
        return self.sistema.registrar("Pessoa de teste", "Falha", "Exemplo", prioridade)

    def test_cadastro_e_consulta(self):
        chamado = self.cadastrar()
        self.assertEqual(chamado.id, 1)
        self.assertEqual(self.sistema.consultar(chamado.id), chamado)

    def test_atualizacao(self):
        chamado = self.cadastrar()
        self.sistema.atualizar(chamado.id, tecnico="Equipe A", status="resolvido")
        self.assertEqual((chamado.tecnico, chamado.status), ("Equipe A", "resolvido"))
        self.assertEqual(self.sistema.historico[-1]["acao"], "atualizado")

    def test_exclusao(self):
        chamado = self.cadastrar()
        self.sistema.excluir(chamado.id)
        self.assertEqual(self.sistema.listar(), [])
        self.assertEqual(list(self.sistema.fila), [])

    def test_prioridade_invalida(self):
        with self.assertRaises(ValueError):
            self.cadastrar("urgente")
        self.assertEqual(self.sistema.listar(), [])

    def test_id_inexistente(self):
        with self.assertRaises(KeyError):
            self.sistema.consultar(999)

    def test_fila_fifo(self):
        primeiro = self.cadastrar("baixa")
        segundo = self.cadastrar("alta")
        self.assertEqual(self.sistema.proximo_atendimento(), primeiro)
        self.assertEqual(primeiro.status, "em andamento")
        self.assertEqual(self.sistema.proximo_atendimento(), segundo)

    def test_ordenacao_por_prioridade(self):
        baixa = self.cadastrar("baixa")
        alta = self.cadastrar("alta")
        media = self.cadastrar("media")
        self.assertEqual(self.sistema.listar("prioridade"), [alta, media, baixa])

    def test_persistencia(self):
        chamado = self.cadastrar()
        with TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "dados.json"
            self.sistema.salvar(arquivo)
            recuperado = HelpDesk.carregar(arquivo)
        self.assertEqual(recuperado.consultar(chamado.id), chamado)
        self.assertEqual(recuperado.historico, self.sistema.historico)
        atendido = recuperado.proximo_atendimento()
        self.assertEqual((atendido.id, atendido.status), (chamado.id, "em andamento"))
        self.assertEqual(recuperado.proximo_id, chamado.id + 1)

    def test_fila_vazia(self):
        with self.assertRaises(LookupError):
            self.sistema.proximo_atendimento()

    def test_reabertura(self):
        primeiro = self.cadastrar()
        segundo = self.cadastrar()
        self.sistema.proximo_atendimento()
        self.sistema.atualizar(primeiro.id, status="aberto")
        self.assertEqual(list(self.sistema.fila), [segundo.id, primeiro.id])


if __name__ == "__main__":
    unittest.main()
