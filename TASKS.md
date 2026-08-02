# TASKS — refatoração do repositório

Quadro de trabalho da skill `repo-refactor`. Uma unidade equivale a um commit ou menos.

**Categoria:** Educacional/Estudo + Artigos (híbrida)
**Público:** recrutadores, colegas de turma, você no futuro
**Visibilidade:** público
**Fora dos limites:** nada. Histórico do git nunca foi reescrito.

## Matriz de fases

| Fase | Aplica | Estado |
|---|---|---|
| 0 Entrevista | sim | ✅ |
| 1 Sondagem | sim | ✅ |
| 2 Classificar e planejar | sim | ✅ |
| 3 Subtrair | sim | ✅ |
| 4 Reestruturar | sim, média | ✅ |
| 5 Código e conteúdo | sim | ✅ |
| 6 Hygiene files | conjunto completo + CITATION | ✅ |
| 7 Automação | lint, links, build LaTeX | ✅ |
| 8 README | sim, com Mermaid e badges | ✅ |
| 9 Entrega | push na branch | ✅ |

---

## Fase 3 — Subtrair

- [x] Remover 6 artefatos LaTeX do rascunho IEEE (195 KB)
- [x] Escrever `.gitignore` de LaTeX, escritório, sistema e Python
- [x] Confirmar que não sobra artefato LaTeX na árvore
- [x] **D1** `info.md` → movido para `disciplinas/informatica-e-sociedade/fontes/`
      como `links-energia-e-clima.md`, com cabeçalho de contexto
- [x] **D2** `IEEEtran_HOWTO.pdf` removido (656 KB)
- [x] **D3** Cópia duplicada de `IEEEtran.cls` removida (284 KB). Era o mesmo
      V1.8b, só com fim de linha CRLF
- [x] `templates/ifslides2024/` removido (268 KB)
- [x] Template IEEE em branco e PDF de compilação do rascunho removidos (212 KB)
- [x] `fig1.png` removido (16 KB)

Total removido: **1589 KB**.

## Fase 4 — Reestruturar

- [x] Criar `artigos/` e mover os três trabalhos
- [x] Criar `disciplinas/etica-exercicio-profissional/`
- [x] Criar `disciplinas/informatica-e-sociedade/`
- [x] Criar `templates/`
- [x] Tirar o hash de download dos nomes dos PDFs de aula
- [x] Corrigir os 21 links internos quebrados pela movimentação

69 renomeios detectados pelo git, 64 deles a 100% de similaridade.

## Fase 5 — Código e conteúdo

- [x] Desembrulhar 11 arquivos `.md` que eram JSON cru do conversor de PDF
- [x] Remover 33 tags `<page_number>` dos mesmos arquivos
- [x] Corrigir 4 URLs com `%20` injetado no meio do domínio
- [x] `ruff check` — 8 erros `F541` corrigidos, agora limpo
- [x] Rodar `generate_diagrams.py` — 8 PNG gerados
- [x] **Defeito real:** `biblatexfix.sty` ausente do diretório LaTeX de Ética
- [x] Compilar as árvores LaTeX e registrar o resultado

## Fase 6 — Hygiene files

- [x] **D4** Licença: Creative Commons Attribution 4.0 International
- [x] `LICENSE` com escopo e lista de material de terceiros
- [x] `CONTRIBUTING.md`
- [x] `CODE_OF_CONDUCT.md` — Contributor Covenant 2.1
- [x] `SECURITY.md`
- [x] `CHANGELOG.md` — Keep a Changelog 1.1.0
- [x] `CITATION.cff` do artigo publicado
- [x] 3 formulários de issue + `config.yml`
- [x] `.github/PULL_REQUEST_TEMPLATE.md`

## Fase 7 — Automação

- [x] `ci.yml` — ruff, diagramas e links relativos
- [x] `latex.yml` — compila e publica os PDFs como artefato
- [x] `links-externos.yml` — verificação semanal de URLs
- [x] `.github/scripts/check_links.py` — substitui action de terceiros
- [x] `.github/dependabot.yml`
- [x] Validar que todo YAML faz parse

Nenhuma action de terceiros. Nada a fixar em SHA.

## Fase 8 — README

- [x] **D5** Idioma: português só
- [x] Linha de badges pela sintaxe do shields.io
- [x] Sumário com links de volta ao topo
- [x] Diagrama Mermaid validado com `mmdc`
- [x] Tabela de resultados verificados
- [x] 3 marcadores de imagem `TODO(img)`

## Fase 9 — Entrega

- [x] Push na branch `claude/assimetria-informacao-doc-9u0ong`
- [x] Relatório final

---

## Decisões que continuam com você

| Item | Situação |
|---|---|
| Badges do shields.io | Montados pela sintaxe documentada. O proxy deste ambiente bloqueia `img.shields.io`, então eu **não** confirmei que renderizam |
| Badges de workflow | Vão mostrar "no status" até os workflows rodarem na branch `main` |
| Imagens `TODO(img)` | Três marcadores no README. Só você pode produzi-las |
| `manual_iftex2024.tex` | Não compila sem `-shell-escape` e `pygmentize`. É manual de terceiros |
| Links de publicação | O proxy bloqueia os dois domínios. Registrados como você passou, sem abrir |
