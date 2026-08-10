#  Sistema de Verificação e Controle de Estoque em Python

> **Aviso:** Este projeto foi desenvolvido exclusivamente para fins de **estudo e aprendizado prático** na disciplina de **Engenharia de Software** do Centro Universitário Internacional UNINTER.

---

## Sobre o Projeto

Este repositório contém um **Sistema de Controle e Verificação de Estoque** desenvolvido em **Python**, criado para simular o gerenciamento de entradas e saídas de materiais em um almoxarifado.

O projeto abrange desde a levantamento de requisitos e organização em metodologia ágil (Scrum/Kanban) até a implementação prática e execução dos testes em terminal[cite: 1].

---

## Funcionalidades

- **Cadastro de Produtos:** Permite cadastrar produtos com `ID`, `Nome` e `Quantidade inicial`[cite: 1].
- **Registro de Entrada:** Adiciona saldo ao estoque com validação de existência do produto e registro de data/hora e responsável[cite: 1].
- **Registro de Saída:** Subtrai saldo do estoque validando se há quantidade disponível suficiente (evitando saldo negativo)[cite: 1].
- **Listagem de Estoque:** Exibe a situação atual do saldo de todos os itens[cite: 1].
- **Histórico de Movimentações:** Registra e lista todas as transações (tipo, produto, quantidade, responsável e data/hora)[cite: 1].

---

## Requisitos do Sistema

O sistema foi modelado com base nas Histórias de Usuário do projeto:

### Requisitos Funcionais (RF)
- **RF01:** Gerenciar produtos já cadastrados[cite: 1].
- **RF02:** Informar quantidade recebida e data de entrada[cite: 1].
- **RF03:** Atualizar automaticamente o saldo em estoque[cite: 1].
- **RF04:** Informar a quantidade a ser retirada em operações de saída[cite: 1].
- **RF05:** Validar saldo disponível antes de autorizar a saída[cite: 1].
- **RF06:** Registrar movimentações com data, hora e responsável[cite: 1].

### Requisitos Não Funcionais (RNF)
- **RNF01:** Tempo de resposta das operações de até 5 segundos[cite: 1].
- **RNF02:** Disponibilidade durante o expediente de trabalho[cite: 1].
- **RNF03:** Garantia de consistência de dados (impedir saldo negativo)[cite: 1].
- **RNF04:** Interface simples e intuitiva[cite: 1].
- **RNF05:** Manutenção de histórico rastreável[cite: 1].
- **RNF06:** Código modular e flexível para futuras expansões[cite: 1].

---

## Organização do Projeto (Kanban / Scrum)

O acompanhamento das tarefas do projeto foi estruturado segundo a metodologia ágil **Scrum** em um quadro **Kanban**:

| Tarefa | Status | Responsável |
| :--- | :---: | :--- |
| Levantamento de Requisitos | 🟢 Concluído | Analista de Sistemas |
| Modelagem do Banco de Dados | 🟢 Concluído | DBA |
| Função de Entrada de Estoque | 🔵 Em andamento | Desenvolvedor Backend |
| Função de Saída de Estoque | 🔵 Em andamento | Desenvolvedor Backend |
| Testes Unitários do Sistema | 🔴 Em atraso | Analista de QA |
| Documentação Técnica | 🔴 Em atraso | Analista de Sistemas |

---

## Tecnologias Utilizadas

- **Linguagem:** Python 3.x
- **Módulos Nativos:** `datetime` (para manipulação de datas e horários)

---

## Como Executar o Projeto

1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone este repositório:
   ```bash
   git clone [https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git](https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git)
