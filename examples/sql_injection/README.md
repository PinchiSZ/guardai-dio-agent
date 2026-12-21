# Exemplo didático: SQL Injection antes e depois

> **Aviso de segurança:** o exemplo em `vulnerable/` é intencionalmente inseguro.
> Use apenas em laboratório local, com banco isolado e dados fictícios. Não execute
> em sistemas reais, de terceiros ou sem autorização. O objetivo é ensinar a
> diferença entre uma consulta vulnerável e uma correção defensiva.

## O que está aqui

- `vulnerable/app.py`: exemplo deliberadamente vulnerável a SQL Injection.
- `fixed/app_secura.py`: versão corrigida com consulta parametrizada e hash de senha.
- `seed.py`: cria os dois bancos de teste fictícios.
- `test_examples.py`: testes automatizados com `unittest` e biblioteca padrão.

## Diferenças principais

O exemplo vulnerável monta a consulta SQL com f-string e compara a senha em texto
puro. Isso permite que uma entrada altere a estrutura da consulta e contorne a
autenticação. É o caso clássico de SQL Injection (CWE-89), com impacto na
autenticação e possivelmente nos dados acessíveis pela aplicação.

O exemplo corrigido usa consulta parametrizada, então o valor da entrada nunca é
interpretado como SQL. Ele armazena senha com PBKDF2-HMAC-SHA256 (600.000
iterações), gera salt por usuário, compara o hash em tempo constante, usa um hash
fictício para equalizar o tempo de resposta quando o usuário não existe, retorna
mensagens genéricas, limita o tamanho de usuário/senha e usa timeout na conexão.
Ainda assim, é um exemplo didático: não é produção e não substitui rate limiting,
MFA, gestão de sessão, logging e demais controles de uma aplicação completa.

A correção também muda o modelo de armazenamento: o exemplo vulnerável usa senha
em texto puro no banco; o corrigido espera um hash. Por isso, `seed.py` cria dois
bancos separados. Não use a mesma senha em texto puro como se funcionasse no
corrigido.

## Execução

Pré-requisitos: Python 3.10+ e biblioteca padrão. Não há dependências externas.

Do diretório `examples/sql_injection`:

```bash
python seed.py
```

Isso cria:

- `vulnerable/banco_de_dados.db`, com a senha de teste em texto puro;
- `fixed/banco_de_dados.db`, com a senha de teste armazenada como hash.

A credencial de teste é `admin` / `SenhaTeste123!`.

### Exemplo vulnerável

```bash
cd vulnerable
python - <<'PY'
from app import fazer_login

print(fazer_login("admin", "SenhaTeste123!"))
print(fazer_login("admin' OR '1'='1' --", "qualquer"))
PY
```

Resultado esperado:

```text
Acesso Permitido!
Acesso Permitido!
```

A segunda chamada demonstra o bypass de autenticação pelo exemplo vulnerável.

### Exemplo corrigido

```bash
cd ../fixed
python - <<'PY'
from app_secura import fazer_login

print(fazer_login("admin", "SenhaTeste123!", caminho_bd="banco_de_dados.db"))
print(fazer_login("admin' OR '1'='1' --", "qualquer", caminho_bd="banco_de_dados.db"))
PY
```

Resultado esperado:

```text
Acesso Permitido!
Acesso Invalido!
```

A senha errada também retorna `Acesso Invalido!`.

## Testes

Do diretório `examples/sql_injection`:

```bash
python -m unittest test_examples -v
```

A suíte contém 6 testes automatizados com `unittest`: 3 para a versão vulnerável e 3 para a versão corrigida. Na última execução, todos os 6 passaram.

Os testes usam bancos temporários e verificam:

- login válido no exemplo vulnerável e no corrigido;
- senha incorreta nos dois;
- injeção de SQL contorna a autenticação no vulnerável e é rejeitada no corrigido.

O exemplo corrigido usa PBKDF2 com 600.000 iterações, então os testes podem ser
um pouco lentos. Isso é esperado; não reduza a força do hash apenas para acelerar
os testes sem justificativa.

## Limitações

- O exemplo vulnerável é inseguro por design e não deve ser implantado.
- O exemplo corrigido é didático e não é uma solução de produção completa.
- Não há rate limiting, MFA, gestão de sessão, logging estruturado ou proteção
  contra abuso além dos controles mostrados no código.
- Os dados são fictícios e o banco é local/SQLite; não houve teste contra serviços
  de terceiros.
- O `seed.py` sobrescreve os bancos gerados em `vulnerable/` e `fixed/`.
- Ao alterar os exemplos, preserve a vulnerabilidade intencional em `vulnerable/`
  e não enfraqueça as correções em `fixed/`.