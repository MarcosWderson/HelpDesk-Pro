# HelpDesk Pro

Projeto acadêmico de Estrutura de Dados para gerenciar chamados de suporte técnico pelo terminal. Usa um dicionário para consulta por ID, uma fila FIFO para atendimento e uma lista para histórico. A listagem usa Insertion Sort e pode ser ordenada por ID, título ou prioridade. O atendimento segue a ordem de chegada.

## Como executar

Use Python 3.10 ou superior. Na pasta do projeto, execute:

```sh
python main.py
```

O menu permite cadastrar, consultar, atualizar, excluir, listar e atender chamados, além de consultar o histórico. Os dados são gravados em `dados.json` na pasta em que o comando é executado. Digite `0` para sair.

## Testes

```sh
python -m unittest -v testes.py
```

O sistema e os testes usam apenas a biblioteca padrão do Python.

## Documentação

- [Relatório técnico](Relatorio_HelpDesk_Pro.pdf)
- [Fluxograma](Fluxograma_HelpDesk_Pro.pdf)
- [Roteiro de apresentação](ROTEIRO_APRESENTACAO.md)

Os PDFs são os originais. O relatório cita um script de geração que não acompanhava os arquivos disponíveis.
