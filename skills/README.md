# Skills do DIO Agent

## O que é uma skill

Uma **skill** é um guia passo a passo que ensina o agente a executar uma tarefa específica bem feita. Em vez de deixar o agente improvisar, a skill dá um processo claro a seguir.

Cada skill fica em uma pasta dentro de `skills/`, com um arquivo `SKILL.md` obrigatório. O `SKILL.md` contém as instruções operacionais completas: quando usar a skill, o processo a seguir e as regras de atuação. Algumas skills também têm um `README.md` complementar, com uma visão geral para quem está conhecendo a skill; ele não substitui nem descarta o `SKILL.md`.

O que faz o DIO Agent usar a skill é o registro dela no `AGENTS.md`.

## Como o agente usa as skills

O estudante não precisa "chamar" a skill. Basta conversar de forma natural. O agente identifica a necessidade e aplica a skill certa por trás dos panos.

Por exemplo, se o estudante diz "não sei por onde começar", o agente usa a skill de plano de estudos.

A lista oficial de skills, com quando usar cada uma, fica na seção **Skills** do [`AGENTS.md`](../AGENTS.md). O [README.md](../README.md) traz a mesma lista em linguagem para o estudante, com exemplos de pedido.

## Estrutura de uma skill

```
skills/
├── README.md              Este guia
├── <nome-da-skill>/
│   └── SKILL.md           Instruções operacionais (obrigatório)
└── <nome-da-skill>/
    ├── SKILL.md           Instruções operacionais
    └── README.md          Complementar (opcional)
```

As skills atuais seguem esse padrão:

| Skill | Instruções |
|-------|-----------|
| Plano de estudos | [`study-plan/SKILL.md`](study-plan/SKILL.md) |
| Destravar desafio | [`unblock-challenge/SKILL.md`](unblock-challenge/SKILL.md) |
| Explicar conceito | [`explain-concept/SKILL.md`](explain-concept/SKILL.md) |
| Pesquisa na web | [`web-search/SKILL.md`](web-search/SKILL.md) |
| Revisão de portfólio | [`portfolio-review/SKILL.md`](portfolio-review/SKILL.md) |
| Caminho AI Builder | [`ai-builder-path/SKILL.md`](ai-builder-path/SKILL.md) |
| Análise de vulnerabilidades | [`vulnerability-analysis/SKILL.md`](vulnerability-analysis/SKILL.md) |
| Segurança de redes | [`network-security/SKILL.md`](network-security/SKILL.md) |

A lista oficial, com o uso de cada uma, está no `AGENTS.md`; o README da raiz mostra as skills para o estudante.

## Como criar uma nova skill

1. Crie uma pasta dentro de `skills/` com um nome curto em inglês (ex.: `study-plan`), seguindo o padrão das existentes.
2. Adicione um arquivo `SKILL.md` com o cabeçalho (`name`, igual ao nome da pasta, e `description`, que diz quando usar a skill) e o processo passo a passo, incluindo as regras de atuação. Use as skills existentes como modelo.
3. Registre a skill em dois lugares: na tabela da seção **Skills** do `AGENTS.md`, para o agente saber quando usá-la, e na tabela de skills do `README.md` da raiz, para o estudante saber que ela existe.
4. Se quiser uma visão geral para leitores, crie um `README.md` na pasta. Ele deve ser complementar: aponte para o `SKILL.md` e evite repetir o processo operacional, que já está completo ali.

Mantenha a skill curta e direta. Ela é lida pelo agente a cada uso, então cada linha a mais custa tokens. Não crie um `README.md` apenas para duplicar o `SKILL.md`.
