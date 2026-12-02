# Roteiro de apresentação — HelpDesk Pro (4 a 6 minutos)

**1. Introdução (40 s).** “O HelpDesk Pro é um sistema de chamados para suporte de TI. Ele organiza solicitações de usuários e ajuda a controlar atendimentos.”

**2. Estruturas de dados (1 min).** Dicionário: encontra chamados pelo ID, com busca média O(1). Fila (`deque`): mantém ordem de chegada, FIFO. Lista: registra o histórico e permite ordenar registros. Explique que a prioridade é usada na listagem, **não** muda a ordem da fila.

**3. Demonstração (2 min).** Execute `python main.py`. Cadastre dois chamados com prioridades diferentes. Consulte o ID 1. Atualize técnico e status. Liste por prioridade e mostre o Insertion Sort. Atenda o próximo chamado aberto e explique FIFO. Consulte histórico. Tente consultar ID 999 para mostrar tratamento de erros. Encerre com 0 e reabra para provar persistência.

**4. Algoritmo e testes (1 min).** “Insertion Sort percorre a lista, insere cada elemento na posição correta e tem pior caso O(n²). Os 10 testes automatizados passaram.” Execute `python -m unittest -v testes.py`.

**5. Conclusão (20 s).** “O projeto atende aos requisitos de cadastro, consulta, atualização, exclusão, ordenação, duas ou mais estruturas de dados, erros e testes.”

## Perguntas prováveis

**Por que deque?** Porque `append` e `popleft` são eficientes para fila FIFO.

**Por que dicionário?** Para consultar por ID sem percorrer todos os registros na média.

**O que é Big O?** Uma forma de descrever como o custo do algoritmo cresce com a quantidade de dados.

**Por que não banco de dados?** O professor não exige banco; o JSON preserva os dados e as estruturas ficam visíveis no código.

**Qual a limitação?** O sistema é local, sem autenticação ou acesso simultâneo, adequado ao escopo didático.
