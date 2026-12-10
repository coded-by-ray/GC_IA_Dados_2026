
# RayFlow — Controle Financeiro Automatizado

Projeto desenvolvido durante a formação em Inteligência Artificial e Dados do Geração Caldeira 2026.

## Sobre o projeto

O RayFlow é uma solução de automação financeira desenvolvida no n8n, com o objetivo de facilitar o registro, a organização e o acompanhamento de despesas pessoais.

A solução automatiza tarefas manuais de controle financeiro, permitindo categorizar despesas, armazenar informações e gerar relatórios semanais por e-mail.

## Problema identificado

A dificuldade de manter um controle financeiro pessoal atualizado pode resultar na falta de organização, no esquecimento de despesas e na pouca visibilidade sobre os hábitos de consumo.

O RayFlow busca solucionar esse problema por meio da automação de processos, reduzindo tarefas manuais e facilitando o acompanhamento financeiro.

## Funcionalidades

- Registro de despesas por formulário.
- Validação automática dos dados.
- Categorização de despesas por palavras-chave.
- Armazenamento no Google Sheets.
- Tratamento de valores inválidos.
- Cálculo do total e da média de despesas.
- Identificação da categoria com maior gasto.
- Agrupamento por categoria e forma de pagamento.
- Geração de relatórios financeiros semanais.
- Envio automatizado de relatórios por e-mail.

## Tecnologias utilizadas

- n8n
- JavaScript
- HTML
- CSS
- Google Sheets
- Gmail
- Google Cloud
- OAuth 2.0
- JSON
- Git e GitHub

## Workflows

### 01 — Registro de despesas

Responsável pela coleta, validação, categorização e armazenamento das despesas.

![Workflow de registro de despesas](evidencias/rayflow-workflow-registro-despesas.png)

[Visualizar código do workflow](workflows/rayflow-registro-despesas.json)

### 02 — Relatório financeiro automatizado

Responsável pelo processamento das despesas da semana anterior e pelo envio do relatório financeiro às segundas-feiras, às 8h, no horário de Brasília.

![Workflow de relatório financeiro](evidencias/rayflow-workflow-relatorio-financeiro.png)

[Visualizar código do workflow](workflows/rayflow-relatorio-financeiro.json)

## Estrutura do projeto

```text
rayflow-n8n/
├── workflows/
│   ├── rayflow-registro-despesas.json
│   └── rayflow-relatorio-financeiro.json
├── evidencias/
│   ├── rayflow-workflow-registro-despesas.png
│   └── rayflow-workflow-relatorio-financeiro.png
├── README.md
└── documentacao.pdf
```

## Validação e testes

Foram realizados testes para verificar o funcionamento das seguintes etapas:

- Registro de despesas pelo formulário.
- Categorização automática.
- Armazenamento dos dados no Google Sheets.
- Rejeição de valores negativos ou iguais a zero.
- Processamento dos indicadores financeiros.
- Envio do relatório por e-mail.

Os workflows foram publicados no ambiente n8n. A execução automática pelo agendamento semanal ainda deverá ser acompanhada.

## Segurança e configuração

Os arquivos JSON disponibilizados neste repositório foram sanitizados para preservar informações pessoais e referências privadas.

Para executar a automação em outro ambiente, é necessário:

1. Importar os workflows no n8n.
2. Configurar as credenciais do Google Sheets e Gmail.
3. Criar e vincular a planilha de despesas.
4. Configurar o destinatário do relatório.
5. Testar e publicar os workflows.

## Documentação

[Documentação descritiva do projeto](documentacao.pdf)

## Desenvolvedora

**Rayssa Soares da Silva**

Geração Caldeira 2026 — Trilha IA & Dados.

[GitHub](https://github.com/coded-by-ray)

---

RayFlow — Tecnologia e automação para uma vida financeira mais organizada.
