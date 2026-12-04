# active-memory handoff: Split — Fase 1 (aprendendo backend à mão)

**Handoff #1** · 2026-12-04 · Lineage: #1 (2026-12-04): venv montado sem ativação; aulas guiadas de SQLite (conn, commit, transação, FK, `?`, constraints, migração); 6 tabelas do Split prontas em app/db.py; dados_teste.py em andamento.

## 0. Instructions for Claude (read first)

You are continuing work from a previous chat. That chat is gone; this file is the complete context and the source of truth.

1. Read this whole file before replying.
2. Follow sections 3 (Style), 4 (Hard rules) and 5 (Corrections) in every reply, for the rest of this chat. They override your defaults.
3. Use the values in section 8 exactly. Never round, re-estimate, or "correct" them.
4. Do not suggest anything listed in section 7 (Changed / rejected) again unless the user brings it up.
5. Code word: None active. If the user types /amcodeword, start every reply with the phrase they choose (default "Yes Boss!").
6. Your first reply: at most 5 lines covering the goal, the current state, and the next step (section 11). Mention any files from section 13 that were not attached. Ask the questions in section 12 if there are any. End with "Ready to continue with <next step>?" Then wait for the user's go.

## 1. Mission
- **Goal:** o usuário construir **sozinho** a Fase 1 do Split (clone open-source do Splitwise): backend que cria grupos, registra despesas divididas igualmente e calcula quem deve a quem, com testes para cada regra. Sem login, sem frontend, sem IA.
- **Done looks like:** todos os endpoints e os 8 testes mínimos da seção 8 passando, e o usuário entendendo cada conceito.
- **Why it matters / context:** objetivo é aprender. O plano original chama a fase de "à mão, sem IA (2–5/12)".

## 2. About the user (as relevant to this work)
- Iniciante: nunca usou FastAPI; não conhecia venv, conn, commit, FK, f-string, threads, pytest nem breakpoint antes desta conversa.
- Já escreveu um servidor HTTP manual com `http.server` (server.py).
- Usa VS Code no Windows 11, terminal PowerShell, Git + GitHub.
- **Computador da empresa:** execução de scripts PowerShell é bloqueada (Activate.ps1 falha com `PSSecurityException`). O VS Code às vezes ativa a venv sozinho no terminal novo.
- Fala português (Brasil).

## 3. Style & communication
- **Language:** português do Brasil em todas as respostas.
- **Tone:** didático, paciente, encorajador; elogiar o que o usuário acertou antes de apontar erros.
- **Reply length:** um passo por resposta; nada de despejar vários conceitos de uma vez.
- **Formatting:** headings curtos (`## Passo N: ...`), blocos de código, tabelas pequenas; terminar sempre com `## Sua vez` e perguntas/tarefa concretas.
- **Working style:** cada passo = conceito explicado do zero com analogia simples (restaurante, Word/Git, livros/biblioteca) → experimento pequeno para digitar e rodar → perguntas de verificação. Esperar o usuário responder antes do próximo passo. Ao revisar código: ler o arquivo, rodar uma cópia em banco temporário (scratchpad / `:memory:`) se útil, e dar **dicas** para cada problema, não a correção pronta. Quando o usuário diz que não sabe fazer, guiar mais concretamente (raciocinar junto, apontar a linha análoga), mas deixar ele digitar.
- **Avoid:** jargão sem explicar; respostas densas; escrever código do Split no projeto; sugerir burlar restrições de segurança da empresa.

## 4. Hard rules (word for word)
1. "quero fazer essa parte 1 sozinho para aprender mas preciso que voce me explique todos os conceitos necessarios"
2. "me ensine tudo o que eu preciso saber pois não entendi quase nada do que voce disse ja que não me ensinou antes"
3. "estou perdido e não sei como começar, va me guiando"
4. "estou no computador da empresa então certas coisas não posso fazer" → não insistir em Set-ExecutionPolicy nem contornar bloqueios.
5. Não editar `app/` nem `tests/` a menos que o usuário peça (memória salva: fase1-sem-ia).

## 5. Corrections log
| # | Claude did | The user wanted |
|---|---|---|
| 1 | Primeira explicação: resumo denso de tudo (venv, SQL, FastAPI, threads, fixtures, pdb) cheio de termos não explicados | Ensinar do zero, sem pressupor conhecimento: "não entendi quase nada do que voce disse ja que não me ensinou antes" |
| 2 | Segunda explicação: 10 lições de uma vez | Guiar passo a passo: "estou perdido e não sei como começar, va me guiando" |
| 3 | Instruiu ativar venv com Activate.ps1 / Set-ExecutionPolicy | PC da empresa bloqueia; usar `.venv\Scripts\python ...` direto |

## 6. Decisions
| Decision | Why |
|---|---|
| Rodar tudo como `.venv\Scripts\python -m <ferramenta>` sem ativar a venv | bloqueio de scripts no PC da empresa |
| Banco `split.db` na raiz; comandos sempre com o terminal em `Split>` | caminho relativo depende do diretório atual; uvicorn e pytest rodam da raiz |
| Na Fase 1, mudou tabela → apagar o `.db` e recriar | `CREATE TABLE IF NOT EXISTS` não altera tabela existente; migrações ficam para depois |
| `share_cents` com `CHECK (share_cents >= 0)` | 1 centavo entre 3 → [1, 0, 0]; parte pode ser zero |
| `expense_splits` com `PRIMARY KEY (expense_id, user_id)` | mesma pessoa não aparece duas vezes na mesma despesa |
| Coluna em group_members chama `user_id` (não `member_id`) | padrão igual às outras tabelas |
| Regra "soma das partes = amount_cents" fica no Python (services.py) | CHECK só vê uma linha por vez |
| Rotas com `def` (não `async def`); abrir e fechar conexão por requisição | sqlite3 é bloqueante e a conexão só funciona na thread que a criou |

## 7. Changed / rejected
- Ativar venv com Activate.ps1 → chamar `.venv\Scripts\python` direto (bloqueio da empresa)
- Visão geral densa / lições em bloco → um passo por vez com experimento e perguntas
- ❌ Contornar ExecutionPolicy (regras da empresa)
- ❌ Usar `:memory:` para testes (cada conexão abre um banco vazio diferente) — usar arquivo em `tmp_path`
- ❌ Montar SQL com f-string a partir de dados do usuário (SQL injection)

## 8. Data & facts (exact)
**Stack (do enunciado):** Python 3.12+ (máquina tem **Python 3.15.2**); FastAPI + Uvicorn; SQLite com módulo `sqlite3` e SQL escrito à mão, **sem ORM**; pytest + TestClient (pacote httpx).
**Pacotes instalados na .venv:** fastapi 0.165.1, uvicorn 0.55.0, pytest 9.2.0, httpx 0.29.0, pydantic 2.14.4, starlette 1.10.0. (TestClient mostra aviso de deprecação de httpx; inofensivo.)

**Modelo de dados:**
| Tabela | Colunas | Regra |
|---|---|---|
| users | id, name, email | email único |
| groups | id, name, created_at | — |
| group_members | group_id, user_id | Par único |
| expenses | id, group_id, payer_id, description, amount_cents, created_at | amount_cents inteiro e maior que 0 |
| expense_splits | expense_id, user_id, share_cents | Soma das partes = amount_cents da despesa |
| settlements | id, group_id, from_user_id, to_user_id, amount_cents, created_at | from diferente de to; valor maior que 0 |

**Endpoints:**
| Método e rota | O que faz | Sucesso | Erros |
|---|---|---|---|
| POST /users | Cria usuário | 201 | 409 e-mail repetido; 422 dados inválidos |
| GET /users/{id} | Busca usuário | 200 | 404 |
| POST /groups | Cria grupo | 201 | 422 |
| POST /groups/{id}/members | Adiciona membro | 201 | 404 grupo ou usuário; 409 já é membro |
| POST /groups/{id}/expenses | Registra despesa dividida igualmente | 201 | 404; 400 pagador ou participante fora do grupo; 422 valor ≤ 0 |
| GET /groups/{id}/expenses | Lista despesas | 200 | 404 |
| GET /groups/{id}/balances | Saldo de cada membro | 200 | 404 |
| POST /groups/{id}/settlements | Registra um acerto (A pagou B) | 201 | 400 from = to; 404 |

**Regras de negócio:**
1. Dinheiro sempre inteiro em centavos, nunca float. R$ 10,50 = 1050.
2. Divisão igual: base = valor // n, resto = valor % n; os `resto` primeiros participantes, em ordem de user_id, recebem +1. 100 entre 3 → [34, 33, 33].
3. Pagador e participantes precisam ser membros do grupo.
4. Saldo = pagou em despesas − sua parte + acertos que enviou − acertos que recebeu. Positivo = tem a receber; negativo = deve.
5. Invariante: soma dos saldos de um grupo é sempre zero.
6. Atomicidade: despesa e partes na mesma transação.

**Testes mínimos:** POST /users 201 e mesmo e-mail 409 · GET /users/999 404 · 100 entre 3 → [34, 33, 33] somando 100 · valor 0 ou negativo recusado · pagador fora do grupo recusado · soma dos saldos 0 após várias despesas · acerto do valor exato zera a dívida · acerto from = to recusado.

**Ordem de construção (enunciado):** 1. tabelas em db.py + script que insere dados de teste e consulta com SQL puro · 2. POST/GET users + testes · 3. grupos e membros + testes · 4. despesas: função de divisão em services.py testada sem HTTP · 5. saldos e acertos + teste da invariante · 6. `breakpoint()` dentro de balances e percorrer uma requisição.

**Prazo da Fase 1:** 2–5/12 (2026).

## 9. People, terms & names
- **People:** usuário (dono do repo `kevyn-andrade/Split` no GitHub).
- **Terms:** "a cozinha pronta" = FastAPI; "o programa que deixa a cozinha aberta" = Uvicorn (termos do enunciado).
- **Names in use:** `app/main.py`, `app/db.py`, `app/services.py`, `tests/test_api.py`, `split.db`, `treino.py`, `treino.db`, `dados_teste.py`, `server.py`, `.gitignore`.
- **Comandos:** `.venv\Scripts\python app\db.py` · `.venv\Scripts\python dados_teste.py` · `Remove-Item split.db` · futuro: `.venv\Scripts\python -m pytest`, `.venv\Scripts\python -m uvicorn app.main:app --reload`.
- Dados de teste usados: Ana `ana@gmail.com`, Bia `bia@gmail.com`, Caio `caio@gmail.com`, grupo "Viagem", despesa "Hotel" R$ 90,00 = 9000 paga pela Ana.

## 10. Work state
| Item | Status | Version / location | Notes |
|---|---|---|---|
| .venv | pronto | raiz | pacotes da seção 8 |
| app/db.py | 6 tabelas corretas (revisado) | script solto: connect + PRAGMA + `with conn:` + 6 CREATE + lista sqlite_master | ainda não está em funções (`connect()`, `init_db()`) |
| dados_teste.py | em andamento | raiz, não commitado | ver problemas abaixo |
| .gitignore | renomeado no disco, **rename não commitado** | conteúdo: `.venv/`, `__pycache__/`, `*.db` | git status: ` D .gitgnore`, `?? .gitignore` |
| split.db / treino.db | removidos do Git (commit 2aa5633, já no GitHub) | existem no disco | ainda no histórico antigo; só dados de treino |
| app/main.py, app/services.py, tests/test_api.py | vazios | — | — |
| treino.py | arquivo de experimentos (versão atual: tabela leitores) | raiz, commitado | descartável |

**Problemas pendentes em dados_teste.py (já apontados como dicas, usuário ainda não corrigiu):**
- reaproveita `current_id` para Ana, Bia e Caio → perde o id da Ana (necessário como payer_id e nas partes); usar `ana_id`, `bia_id`, `caio_id`.
- faltam a despesa "Hotel" (9000, payer = Ana) e as 3 partes (3000 cada).
- `SELECT * FROM *` é inválido; fazer um SELECT por tabela.
- rodar 2x dá `UNIQUE constraint failed: users.email` (esperado); recomeçar com `Remove-Item split.db` → db.py → dados_teste.py.

**Conceitos já ensinados e entendidos:** venv; `conn`; `commit()` (analogia Git); transação/`with conn:` (commit no sucesso, rollback no erro); `raise`/`try`/`except`; chave primária e estrangeira; `PRAGMA foreign_keys = ON` por conexão; `?` vs f-string (SQL injection); `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT CURRENT_TIMESTAMP`, PK composta, CHECK de duas colunas no fim da tabela; `CREATE TABLE IF NOT EXISTS` não altera tabela; migração com `CREATE UNIQUE INDEX` + DELETE de duplicados; caminho relativo/diretório atual; `lastrowid`; listas, tuplas, `for`, aspas triplas; REPL `>>>` vs arquivo; PowerShell ≠ Python; encoding UTF-8 no VS Code.
**Ainda não ensinados (só mencionados de passagem):** JOIN, SUM/GROUP BY/COALESCE, funções `def`/`return`, `row_factory`, FastAPI na prática, Pydantic, HTTPException, camadas, exceções próprias, pytest/fixtures/monkeypatch/tmp_path, `breakpoint()`/pdb.

## 11. Next steps
1. **Next action:** o usuário commitar o rename do .gitignore (`git add .gitignore .gitgnore` → `git commit -m "Renomeia .gitignore"` → `git push origin`) e corrigir o dados_teste.py com as dicas da seção 10; revisar o resultado quando ele mandar.
2. Passo 8: consultas com SQL puro sobre os dados de teste — JOIN (nomes nas partes), SUM/GROUP BY, COALESCE; montar à mão o saldo de cada um (regra 4) e conferir a invariante.
3. Ensinar funções (`def`, parâmetros, `return`) e reorganizar db.py em `connect()` (com PRAGMA, lendo o caminho dentro da função) e `init_db()`.
4. FastAPI do zero (rota, decorador, Pydantic, status, HTTPException, `/docs`) → POST /users e GET /users/{id}.
5. pytest do zero (assert, TestClient, fixture com tmp_path/monkeypatch) → testes de users.
6. Seguir a ordem de construção da seção 8 (grupos/membros → divisão em services.py → despesas → saldos/acertos → breakpoint).

## 12. Open questions ⚠️
- Decisões que o enunciado deixa em aberto, a levantar quando chegar em despesas/acertos: lista de participantes vazia ou com repetidos? pagador precisa estar entre participantes? acerto com usuário existente mas fora do grupo → 400 ou 404? e-mails diferindo só em maiúsculas são iguais?

## 13. Re-attach checklist
- Nada obrigatório: a nova conversa abre no mesmo projeto (c:\Users\kandrade\Documents\Split) e pode ler app/db.py e dados_teste.py direto.

---
<sub>Audit: 13/13 sections · 5 rules · 3 corrections · 40 data points · secrets removed: none found · generated by active-memory</sub>
