

# DIO Agent — GuardAI

<img src="https://flagcdn.com/w20/br.png" width="16" height="11" alt="BR"> **PT** &nbsp; &nbsp;

O DIO Agent é um agente de IA que acompanha estudantes nos Bootcamps, Formações e Cursos da DIO. O GuardAI é uma especialização do agente para cibersegurança defensiva.

## GuardAI

O GuardAI é uma especialização do DIO Agent para mentoria em segurança defensiva. Orienta análise de vulnerabilidades e segurança de rede, sem executar scanners automáticos nem substituir ferramentas de produção. O foco é ambiente próprio, laboratório ou sistema autorizado.

### Persona e conhecimento

A persona está em `agent/persona.md` e a base de conhecimento em `agent/knowledge/security-basics.md`, cobrindo CIA, SQL Injection, senhas, redes e os frameworks CVE/CWE/CVSS e MITRE ATT&CK.

### Skills

- `vulnerability-analysis` — análise de vulnerabilidades com processo de cenário, conceito, risco, correção e validação.
- `network-security` — firewalls, VPNs, proxies, segmentação, monitoramento e proteção de infraestrutura.

As skills são registradas no `AGENTS.md` e nesta tabela de skills abaixo. O foco é defensivo.

### Laboratório SQL Injection

`examples/sql_injection/` contém duas versões de uma aplicação em Python/SQLite:

- `vulnerable/app.py` — consulta montada com f-string, senha em texto puro. Intencionalmente vulnerável.
- `fixed/app_secura.py` — consulta parametrizada, PBKDF2-HMAC-SHA256, salt, comparação em tempo constante, limites de tamanho e timeout.

`seed.py` cria os bancos de teste e `test_examples.py` cobre login válido, senha incorreta e injeção nas duas versões. A saída dos testes está em `docs/evidence/sql_injection_test_output.txt`.

### Execução

Requisitos: Python 3.10+, sem dependências externas.

```bash
cd examples/sql_injection
python seed.py
python -m unittest test_examples -v
```

O seed sobrescreve os bancos gerados e usa a credencial `admin / SenhaTeste123!`, apenas para teste.

### Escopo

As skills são defensivas, voltadas a ambientes próprios, laboratórios ou sistemas autorizados. O laboratório usa dados fictícios e banco local; não é avaliação de sistema real. O exemplo corrigido é didático e não tem controles de produção (rate limiting, MFA, gestão de sessão, logging completo). O exemplo vulnerável deve permanecer isolado e intencionalmente inseguro.

Evidências: saída dos testes em `docs/evidence/sql_injection_test_output.txt` e prints em `docs/evidence/` (`analise_app_vulneravel.png`, `analise_app_corrigido.png`, `perguntas_contexto.png`). O que cada print mostra está descrito em `docs/evidence/README.md`.

## Conceitos básicos

Agente de IA: um chatbot responde perguntas. Um agente vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo.

Harness: o programa onde o agente roda. O agente é o mentor e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.

Skill: uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

## Instalação

### 1. Escolha um harness

Recomendamos o Google Antigravity, que tem limites de uso generosos para quem está começando. Qualquer harness da lista funciona.

| Harness | Documentação |
|---------|--------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2. Baixe o repositório

Com Git:

```bash
git clone https://github.com/PinchiSZ/guardai-dio-agent.git
```

Sem Git: botão Code > Download ZIP, depois extraia.

Abra no harness a pasta que contém o `AGENTS.md`. O harness lê esse arquivo e o agente já sabe quem é.

### 3. Converse

Fale naturalmente. Nas primeiras vezes, use um dos modelos de prompt abaixo.

## Skills

| Skill | Para que serve | Exemplo de pedido |
|-------|----------------|-------------------|
| Plano de estudos | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| Destravar desafio | Conduz até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| Explicar conceito | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| Pesquisa na web | Responde dúvidas atuais com fontes citadas | "Qual a versão estável do Node hoje?" |
| Revisão de portfólio | Dá feedback sobre o portfólio e GitHub | "O que falta no meu GitHub para uma vaga júnior?" |
| Caminho AI Builder | Ajuda a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| Análise de vulnerabilidades | Identifica, compreende e corrige vulnerabilidades | "Como sei se meu aplicativo tem vulnerabilidades?" |
| Segurança de redes | Proteção de redes: firewalls, VPNs, proxies, segmentação e monitoramento | "Como configurar um firewall no Ubuntu?" |

As skills de segurança são defensivas: orientam análises e proteções em ambientes próprios ou autorizados.

A pesquisa na web usa a busca do harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md).

## Modelos de prompt

### Plano de estudos

```text
Quero montar um plano de estudos.

Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
O que já tenho: [um plano de ação ou de estudos, se tiver]
Meu nível hoje: [iniciante, intermediário, avançado]
Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

### Destravar desafio

```text
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.

O que o desafio pede: [cole o enunciado ou o link do repositório]
Onde eu travei: [explique o ponto da dificuldade]
Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

### Explicar conceito

```text
Me explica o conceito de [ex: API, laço de repetição, herança].
Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

### Caminho AI Builder

```text
Quero escolher meu próximo passo na Carreira AI Builder.

O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

## Atualização

Se você usou Git, rode `git pull` na pasta (ou peça para o agente rodar). Se baixou o ZIP, baixe de novo.

## Estrutura

```text
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
├── examples/
│   └── sql_injection/
│       ├── README.md
│       ├── seed.py
│       ├── test_examples.py
│       ├── vulnerable/
│       │   └── app.py
│       └── fixed/
│           └── app_secura.py
├── skills/
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    └── evidence/
```

## Contribuição

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

## Sobre

O DIO Agent foi criado para acompanhar estudantes nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.


---




# DIO Agent — GuardAI

<img src="https://flagcdn.com/w20/gb.png" width="16" height="11" alt="GB"> **EN-GB**

DIO Agent is an AI agent that supports students through DIO's bootcamps, tracks and courses. GuardAI is a specialisation of the agent for defensive cybersecurity.

## GuardAI

GuardAI is a DIO Agent specialisation for defensive security mentoring. It guides vulnerability analysis and network security, without running automated scanners or replacing production tooling. The scope is your own environment, a lab, or an authorised system.

### Persona and knowledge base

The persona lives in `agent/persona.md` and the knowledge base in `agent/knowledge/security-basics.md`, covering CIA, SQL Injection, passwords, networking and the CVE/CWE/CVSS and MITRE ATT&CK frameworks.

### Skills

- `vulnerability-analysis` — vulnerability analysis following a scenario, concept, risk, fix and validation process.
- `network-security` — firewalls, VPNs, proxies, segmentation, monitoring and infrastructure protection.

Skills are registered in `AGENTS.md` and in the skills table below. The focus is defensive.

### SQL Injection lab

`examples/sql_injection/` contains two versions of a Python/SQLite application:

- `vulnerable/app.py` — query built with an f-string, password stored in clear text. Intentionally vulnerable.
- `fixed/app_secura.py` — parameterised query, PBKDF2-HMAC-SHA256, salt, constant-time comparison, length limits and timeout.

`seed.py` creates the test databases and `test_examples.py` covers valid login, wrong password and injection on both versions. Test output is in `docs/evidence/sql_injection_test_output.txt`.

### Running

Requirements: Python 3.10+, no external dependencies.

```bash
cd examples/sql_injection
python seed.py
python -m unittest test_examples -v
```

The seed overwrites the generated databases and uses the credential `admin / SenhaTeste123!`, for testing only.

### Scope

Skills are defensive and meant for your own environment, labs or authorised systems. The lab uses fictional data and a local database; it is not a real-system assessment. The fixed example is didactic and lacks production controls (rate limiting, MFA, session management, full logging). The vulnerable example must stay isolated and intentionally insecure.

Evidence: test output in `docs/evidence/sql_injection_test_output.txt` and screenshots under `docs/evidence/` (`analise_app_vulneravel.png`, `analise_app_corrigido.png`, `perguntas_contexto.png`). What each screenshot shows is described in `docs/evidence/README.md`.

## Basic concepts

AI agent: a chatbot answers questions. An agent goes further: it reads, plans and executes steps to help you reach a goal.

Harness: the program where the agent runs. The agent is the mentor and the harness is the room where you meet. The same mentor can attend different rooms, which is why DIO Agent works across several harnesses.

Skill: a capability of the agent, described as a step-by-step guide. You do not call the skill explicitly: the agent works out what you need and uses the right one on its own.

More terms are in the [Glossary](docs/glossary.md).

## Installation

### 1. Choose a harness

We recommend Google Antigravity, which has generous usage limits for beginners. Any harness in the list works.

| Harness | Documentation |
|---------|---------------|
| Google Antigravity (recommended) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2. Download the repository

With Git:

```bash
git clone https://github.com/PinchiSZ/guardai-dio-agent.git
```

Without Git: Code > Download ZIP, then extract.

Open the folder containing `AGENTS.md` in the harness. The harness reads that file and the agent already knows who it is.

### 3. Start chatting

Speak naturally. For the first few times, use one of the prompt templates below.

## Skills

| Skill | What it is for | Example request |
|-------|----------------|-----------------|
| Study plan | Organises what to study, in what order and in how much time | "I want to finish this bootcamp in 2 months, can you help?" |
| Unblock challenge | Guides you to the solution without handing it over | "I'm stuck on this challenge, can you help?" |
| Explain concept | Explains concepts simply, with analogies and examples | "I don't understand what an API is." |
| Web search | Answers current questions with cited sources | "What is the stable Node version today?" |
| Portfolio review | Gives feedback on your portfolio and GitHub | "What is missing in my GitHub for a junior role?" |
| AI Builder path | Helps you choose the next step in the AI Builder career | "Which AI Builder track fits me?" |
| Vulnerability analysis | Identifies, explains and fixes vulnerabilities | "How do I know if my app has vulnerabilities?" |
| Network security | Network protection: firewalls, VPNs, proxies, segmentation and monitoring | "How do I configure a firewall on Ubuntu?" |

Security skills are defensive: they guide analysis and protection on your own or authorised environments.

Web search uses the harness's built-in search. If it has none, see [how to connect You.com](docs/youcom-mcp.md).

## Prompt templates

### Study plan

```text
I want to build a study plan.

My goal: [e.g. become a back-end dev, finish a bootcamp]
What I want to do at DIO: [link or name of the bootcamp, track, acceleration or career]
What I already have: [a plan, if any]
My current level: [beginner, intermediate, advanced]
Time available: [e.g. 1 hour a day, Monday to Friday]
```

### Unblock challenge

```text
I'm stuck on a [Code, Project or Creative] Challenge at DIO.

What the challenge asks: [paste the statement or the repository link]
Where I'm stuck: [explain the point of difficulty]
My code or repository: [paste code or link, if any]
Help me unblock without handing me the answer.
```

### Explain concept

```text
Explain the concept of [e.g. API, loop, inheritance].
My level: [never seen it, heard of it, want to go deeper]
```

### AI Builder path

```text
I want to choose my next step in the AI Builder career.

What I want to build with AI: [e.g. a product for my business, a piece of software, agents that automate processes, not sure yet]
My programming experience: [none, basic, I work in development]
My goal: [e.g. change career, get an idea off the ground]
```

## Updates

If you used Git, run `git pull` in the folder (or ask the agent to run it). If you downloaded the ZIP, download it again.

## Structure

```text
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
├── examples/
│   └── sql_injection/
│       ├── README.md
│       ├── seed.py
│       ├── test_examples.py
│       ├── vulnerable/
│       │   └── app.py
│       └── fixed/
│           └── app_secura.py
├── skills/
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    └── evidence/
```

## Contributing

Have a skill idea? See [how to create a skill](skills/README.md) and open a pull request.

## About

DIO Agent was built to support students through DIO's bootcamps and tracks. The idea is simple: learning in the AI era is easier when you have a mentor available at any time.
