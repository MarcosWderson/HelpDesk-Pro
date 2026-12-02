"""HelpDesk Pro: gerenciamento didático de chamados com estruturas de dados."""
from collections import deque
from dataclasses import dataclass, asdict
from datetime import datetime
import json
from pathlib import Path

PRIORIDADES = ('alta', 'media', 'baixa')
STATUS = ('aberto', 'em andamento', 'resolvido')

@dataclass
class Chamado:
    id: int
    solicitante: str
    titulo: str
    descricao: str
    prioridade: str
    status: str = 'aberto'
    tecnico: str = ''

class HelpDesk:
    def __init__(self):
        self.chamados = {}       # tabela hash: acesso por ID
        self.fila = deque()     # fila FIFO dos chamados abertos
        self.historico = []     # lista de eventos
        self.proximo_id = 1

    def registrar(self, solicitante, titulo, descricao, prioridade):
        if not all([solicitante.strip(), titulo.strip(), descricao.strip()]):
            raise ValueError('Preencha solicitante, titulo e descricao.')
        prioridade = prioridade.strip().lower()
        if prioridade not in PRIORIDADES:
            raise ValueError('Prioridade invalida: alta, media ou baixa.')
        c = Chamado(self.proximo_id, solicitante.strip(), titulo.strip(), descricao.strip(), prioridade)
        self.chamados[c.id] = c
        self.fila.append(c.id)
        self.proximo_id += 1
        self._evento(c.id, 'criado')
        return c

    def _evento(self, id, acao):
        self.historico.append({'data': datetime.now().isoformat(timespec='seconds'), 'id': id, 'acao': acao})

    def consultar(self, id):
        if id not in self.chamados:
            raise KeyError(f'Chamado {id} nao encontrado.')
        return self.chamados[id]

    def atualizar(self, id, *, titulo=None, descricao=None, prioridade=None, tecnico=None, status=None):
        c = self.consultar(id)
        if titulo is not None:
            if not titulo.strip(): raise ValueError('Titulo vazio.')
            c.titulo = titulo.strip()
        if descricao is not None:
            if not descricao.strip(): raise ValueError('Descricao vazia.')
            c.descricao = descricao.strip()
        if prioridade is not None:
            if prioridade.lower() not in PRIORIDADES: raise ValueError('Prioridade invalida.')
            c.prioridade = prioridade.lower()
        if tecnico is not None: c.tecnico = tecnico.strip()
        if status is not None:
            if status.lower() not in STATUS: raise ValueError('Status invalido.')
            c.status = status.lower()
        if c.status == 'aberto' and id not in self.fila:
            self.fila.append(id)
        elif c.status != 'aberto':
            self.fila = deque(x for x in self.fila if x != id)
        self._evento(id, 'atualizado')
        return c

    def excluir(self, id):
        self.consultar(id)
        del self.chamados[id]
        self.fila = deque(x for x in self.fila if x != id)
        self._evento(id, 'excluido')

    def proximo_atendimento(self):
        """FIFO: retira o primeiro chamado aberto e marca em andamento."""
        while self.fila:
            id = self.fila.popleft()
            if id in self.chamados and self.chamados[id].status == 'aberto':
                c = self.chamados[id]
                c.status = 'em andamento'
                self._evento(id, 'iniciado')
                return c
        raise LookupError('Nao ha chamados aguardando atendimento.')

    def listar(self, ordenar_por='id'):
        """Insertion Sort explicito para demonstracao academica."""
        if ordenar_por not in ('id', 'prioridade', 'titulo'):
            raise ValueError('Ordenacao invalida.')
        itens = list(self.chamados.values())
        def chave(c):
            if ordenar_por == 'prioridade': return (PRIORIDADES.index(c.prioridade), c.id)
            if ordenar_por == 'titulo': return (c.titulo.casefold(), c.id)
            return (c.id,)
        for i in range(1, len(itens)):
            atual = itens[i]
            j = i - 1
            while j >= 0 and chave(itens[j]) > chave(atual):
                itens[j + 1] = itens[j]
                j -= 1
            itens[j + 1] = atual
        return itens

    def salvar(self, arquivo):
        dados = {'proximo_id': self.proximo_id,
                 'chamados': [asdict(c) for c in self.chamados.values()],
                 'fila': list(self.fila), 'historico': self.historico}
        Path(arquivo).write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding='utf-8')

    @classmethod
    def carregar(cls, arquivo):
        sistema = cls()
        caminho = Path(arquivo)
        if not caminho.exists(): return sistema
        dados = json.loads(caminho.read_text(encoding='utf-8'))
        sistema.chamados = {c['id']: Chamado(**c) for c in dados['chamados']}
        sistema.proximo_id = max(int(dados['proximo_id']), max(sistema.chamados, default=0) + 1)
        sistema.fila = deque(id for id in dados['fila'] if id in sistema.chamados and sistema.chamados[id].status == 'aberto')
        sistema.historico = dados['historico']
        return sistema
