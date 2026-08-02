# Como contribuir

Este é um repositório acadêmico. Ele guarda material das disciplinas de Ética e
Exercício Profissional e de Informática e Sociedade do IFMG Campus Bambuí.

As contribuições mais úteis são correções: erro de português, link quebrado,
referência errada ou arquivo que não compila.

## O que aceito

| Tipo | Aceito |
|---|---|
| Correção de erro de português ou de digitação | sim |
| Link quebrado ou referência bibliográfica errada | sim |
| Documento LaTeX que não compila | sim |
| Melhoria no script de diagramas | sim |
| Reescrita do conteúdo acadêmico já entregue | não |
| Adição de material de outras disciplinas | não |

Os trabalhos já entregues e avaliados não mudam de conteúdo. Eles registram o que
foi submetido na época.

## Ambiente

O repositório guarda documentos. Só duas partes executam.

**Script de diagramas:**

```bash
pip install matplotlib numpy
python3 disciplinas/etica-exercicio-profissional/scripts/generate_diagrams.py
```

O script escreve os 8 PNG em `disciplinas/etica-exercicio-profissional/assets/`.

**Documentos LaTeX:**

```bash
cd disciplinas/etica-exercicio-profissional/latex
latexmk -pdf atividade.tex
latexmk -c                     # remove os arquivos auxiliares
```

Você precisa de uma distribuição TeX Live com `texlive-latex-recommended`,
`texlive-latex-extra` e `texlive-lang-portuguese`.

## Antes de abrir um pull request

Rode as duas verificações que a CI também roda:

```bash
ruff check .
python3 disciplinas/etica-exercicio-profissional/scripts/generate_diagrams.py
```

Confira que os links relativos dos arquivos Markdown continuam válidos.

## Nome de branch

Use um prefixo que diga o tipo da mudança:

```text
fix/link-quebrado-guia-de-estudos
docs/corrige-referencia-abnt
chore/atualiza-gitignore
```

## Mensagem de commit

O repositório segue [Conventional Commits](https://www.conventionalcommits.org/).
O tipo e o escopo ficam em inglês. A descrição também.

```text
fix: repair the broken CTAN link in the study guide
docs: add the missing ABNT reference to lista-01
chore: bump the LaTeX ignore rules
```

Tipos em uso: `feat`, `fix`, `docs`, `chore`, `style`, `refactor`.

## Pull request

1. Abra a branch a partir de `main`.
2. Faça um commit por mudança lógica.
3. Preencha o template de PR.
4. Descreva o que você verificou e como.

Não afirme que algo compila sem ter compilado. Se você não conseguiu rodar,
diga isso no PR.
