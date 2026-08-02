# TASKS — refatoração do repositório

Quadro de trabalho da skill `repo-refactor`. Uma unidade equivale a um commit ou menos.

**Categoria:** Educacional/Estudo + Artigos (híbrida)
**Público:** recrutadores, colegas de turma, você no futuro
**Visibilidade:** público
**Fora dos limites:** nada. Histórico do git nunca é reescrito.

## Matriz de fases

A categoria híbrida combina duas linhas da matriz. A base é Educacional/Estudo.
Os artigos recebem o tratamento de Software + Article.

| Fase | Aplica | Motivo |
|---|---|---|
| 3 Subtrair | sim | Artefatos LaTeX e cópias divergentes de template |
| 4 Reestruturar | sim, média | A árvore mistura as duas disciplinas em cinco pastas |
| 5 Código e conteúdo | sim | 1 script Python, 6 fontes LaTeX, 11 Markdown quebrados |
| 6 Hygiene files | conjunto completo + CITATION | Repositório público com artigo publicado |
| 7 Automação | lint, verificação de links, build LaTeX | Educacional pede lint. Artigos pedem build |
| 8 README | sim, com Mermaid e badges | Recrutadores leem primeiro o README |
| 9 Entrega | push na branch | Este ambiente permite push |

---

## Fase 3 — Subtrair

- [x] Remover 6 artefatos LaTeX do rascunho IEEE (195 KB)
- [x] Escrever `.gitignore` de LaTeX, escritório, sistema e Python
- [ ] Rodar `latexmk -c` nas 3 árvores LaTeX e confirmar que não sobra artefato
- [ ] **Decisão D1:** `info.md` na raiz. Links sobre energia renovável, sem relação com
      as duas disciplinas. Manter, mover ou remover?
- [ ] **Decisão D2:** `IEEEtran_HOWTO.pdf`, 656 KB. É o maior arquivo do repositório e
      é manual de terceiros, baixável do CTAN. Remover?
- [ ] **Decisão D3:** duas cópias divergentes de `IEEEtran.cls` (275 KB e 281 KB).
      Consolidar em uma só sob `templates/`?

## Fase 4 — Reestruturar

Aplicar com `git mv` para o histórico seguir o arquivo.

- [ ] Criar `artigos/` e mover os três trabalhos finais para lá
- [ ] Criar `disciplinas/etica-exercicio-profissional/` e reunir `Docs/` e `Etica/`
- [ ] Criar `disciplinas/informatica-e-sociedade/` e reunir `Material Aulas/` e `Trabalho Final/`
- [ ] Criar `templates/` e reunir `ifslides2024-main/`, `iftex2024.cls` e `IEEEtran.cls`
- [ ] Corrigir todos os links internos quebrados pela movimentação

### Layout alvo

```text
info_society/
├── .github/                  workflows, dependabot, templates de issue e PR
├── artigos/
│   ├── direito-autoral-ia/          artigo IEEE de Ética + CITATION.cff
│   ├── assimetria-informacao/       artigo e apresentação de Inf. e Sociedade
│   └── divulgacao/                  texto publicado na Revista Off-line
├── disciplinas/
│   ├── etica-exercicio-profissional/
│   │   ├── notas/                   resumos de aula
│   │   ├── atividades/              atividades entregues
│   │   ├── material/                PDFs do professor
│   │   └── latex/                   fontes .tex e .bib
│   └── informatica-e-sociedade/
│       ├── material/                slides e leituras
│       └── fontes/                  artigos e notas técnicas de referência
├── templates/                       classes LaTeX institucionais e IEEE
└── docs/img/                        imagens do README
```

## Fase 5 — Código e conteúdo

- [ ] **Defeito crítico:** desembrulhar 11 arquivos `.md` que são JSON cru.
      O Markdown real está em `formats.markdown.content`. Hoje eles renderizam
      como JSON escapado no GitHub.
- [ ] Rodar `python3 Docs/scripts/generate_diagrams.py` e comparar os 8 PNG gerados
      com os que estão versionados
- [ ] Rodar `ruff check` no script Python e corrigir o que for mecânico
- [ ] Compilar as 3 árvores LaTeX com `latexmk -pdf` e registrar sucesso ou falha
- [ ] Verificar os links externos dos arquivos Markdown

## Fase 6 — Hygiene files

Ordem fixa: LICENSE, .gitignore, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, CHANGELOG,
templates de issue, template de PR.

- [ ] **Decisão D4:** qual licença? MIT, Apache-2.0, GPL-3.0 ou CC BY 4.0
- [ ] `CONTRIBUTING.md`
- [ ] `CODE_OF_CONDUCT.md` — Contributor Covenant 2.1
- [ ] `SECURITY.md`
- [ ] `CHANGELOG.md` — Keep a Changelog 1.1.0
- [ ] `CITATION.cff` do artigo publicado
- [ ] `.github/ISSUE_TEMPLATE/*.yml` e `config.yml`
- [ ] `.github/PULL_REQUEST_TEMPLATE.md`

## Fase 7 — Automação

- [ ] `.github/workflows/ci.yml` — ruff no script Python
- [ ] `.github/workflows/latex.yml` — compilar os `.tex` e publicar o PDF como artefato
- [ ] `.github/workflows/links.yml` — verificar links quebrados no Markdown
- [ ] `.github/dependabot.yml` — ecossistemas `github-actions` e `pip`
- [ ] Validar que todo YAML faz parse com `yaml.safe_load`

## Fase 8 — README

- [ ] **Decisão D5:** README bilíngue? `README.md` em inglês mais `README.pt-BR.md`
      em português é a convenção para recrutadores internacionais
- [ ] Linha de badges com URLs reais e verificadas
- [ ] Diagrama Mermaid validado com `mmdc`
- [ ] Lista de imagens que só você pode produzir

## Fase 9 — Entrega

- [ ] Push na branch `claude/assimetria-informacao-doc-9u0ong`
- [ ] Relatório final com tamanhos, comandos rodados e saída real
