# Changelog

Todas as mudanças relevantes deste repositório ficam registradas aqui.

O formato segue [Keep a Changelog 1.1.0](https://keepachangelog.com/pt-BR/1.1.0/).

## [Não publicado]

### Adicionado

- Texto de divulgação "Você sabia? Inteligência Artificial e o desafio da
  informação justa", publicado na Revista Off-line do IFMG Bambuí em março de
  2026. Inclui o ODT original, a transcrição em Markdown e a ilustração.
- Versão final do artigo IEEE "Direito autoral em IAs generativas".
- `CITATION.cff` para citação do artigo publicado.
- `LICENSE` com Creative Commons Attribution 4.0 International.
- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` e este `CHANGELOG.md`.
- Templates de issue e de pull request.
- Fluxos de CI: lint do Python, compilação LaTeX e verificação de links.
- `.github/dependabot.yml` para `github-actions` e `pip`.
- `.gitignore` para LaTeX, arquivos de escritório, sistema operacional e Python.
- `TASKS.md` com o quadro da refatoração.

### Modificado

- Árvore reorganizada por finalidade e por disciplina. Os trabalhos finais foram
  para `artigos/`, o material de aula para `disciplinas/` e as classes LaTeX de
  terceiros para `templates/`. Todos os 69 movimentos usaram `git mv`.
- Nomes dos PDFs de aula perderam o hash de download.
- README da raiz reescrito.

### Corrigido

- 11 arquivos `.md` eram despejos crus de JSON de um conversor de PDF. O Markdown
  real estava preso em `formats.markdown.content` e o GitHub renderizava JSON
  escapado. Todos foram desembrulhados.
- 33 tags `<page_number>` removidas dos mesmos arquivos.
- 4 URLs de referência com `%20` injetado no meio do domínio pela extração do PDF.
- `biblatexfix.sty` estava ausente do diretório LaTeX de Ética. `iftex2024.cls`
  exige esse pacote, que não faz parte do TeX Live. Os quatro documentos nunca
  compilaram. Agora `atividade.tex`, `resumo_final.tex` e `exemplo_atividade.tex`
  geram PDF.
- 8 avisos `F541` do `ruff` no script de geração de diagramas.
- 21 links relativos quebrados pela reorganização.

### Removido

- 1394 KB de material de terceiros: template Beamer `ifslides2024`,
  `IEEEtran_HOWTO.pdf`, a cópia duplicada de `IEEEtran.cls`, o template IEEE em
  branco, o PDF de compilação do rascunho e a figura de amostra.
- 195 KB de arquivos auxiliares do LaTeX.

### Depreciado

- `artigos/direito-autoral-ia/rascunho-deprecated/` guarda apenas a fonte do
  rascunho inicial do artigo de Ética. A versão final está na pasta acima.
