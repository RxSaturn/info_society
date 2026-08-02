<!-- TODO(img): docs/img/banner.png — 1280x320, fundo escuro, titulo "Informatica e Sociedade / Etica e Exercicio Profissional", brasao do IFMG a esquerda -->

# Informática e Sociedade | Ética e Exercício Profissional

> Material, atividades e artigos das disciplinas de **Informática e Sociedade** e
> **Ética e Exercício Profissional** — Engenharia de Computação, IFMG Campus Bambuí.

[![CI](https://img.shields.io/github/actions/workflow/status/RxSaturn/info_society/ci.yml?branch=main&label=CI&logo=githubactions&logoColor=white)](https://github.com/RxSaturn/info_society/actions/workflows/ci.yml)
[![LaTeX](https://img.shields.io/github/actions/workflow/status/RxSaturn/info_society/latex.yml?branch=main&label=LaTeX&logo=latex&logoColor=white)](https://github.com/RxSaturn/info_society/actions/workflows/latex.yml)
[![Licença](https://img.shields.io/github/license/RxSaturn/info_society?label=licen%C3%A7a)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Último commit](https://img.shields.io/github/last-commit/RxSaturn/info_society?label=%C3%BAltimo%20commit)](https://github.com/RxSaturn/info_society/commits/main)

---

## Sumário

- [O que é](#o-que-é)
- [Publicado](#publicado)
- [Artigos](#artigos)
- [Estrutura](#estrutura)
- [Mapa](#mapa)
- [Como usar](#como-usar)
- [Ferramentas](#ferramentas)
- [Resultados verificados](#resultados-verificados)
- [Contribuir](#contribuir)
- [Licença](#licença)
- [Contato](#contato)

---

## O que é

Este repositório reúne o trabalho de duas disciplinas do curso de Engenharia de
Computação. Ele guarda notas de aula, atividades entregues, listas resolvidas,
fontes LaTeX e três artigos concluídos. O conteúdo trata de ética profissional,
LGPD, propriedade intelectual, direito autoral em inteligência artificial e
assimetria da informação em decisões automatizadas.

Um dos textos saiu do repositório e chegou ao público geral. Ele foi publicado na
Revista Off-line do Portal Ciência do IFMG Bambuí. O repositório existe para manter
esse material organizado, versionado e reproduzível — quem clonar consegue compilar
os documentos LaTeX e gerar os diagramas do zero.

[↑ Voltar ao sumário](#sumário)

---

## Publicado

### Você sabia? Inteligência Artificial e o desafio da informação justa

<!-- TODO(img): docs/img/artigo-publicado.png — captura da pagina da Revista Off-line, largura 900px, cortada no titulo e nos dois primeiros paragrafos -->

Texto de divulgação científica sobre assimetria da informação em decisões
automatizadas e sobre o Projeto de Lei 2338/2023.

**Autores:** Henrique Augusto Gonçalves Fernandes, Marcus de Resende Chaves Scultori
da Silva e Mirelle Silva Vieira.

| Onde | Link |
|---|---|
| Publicação oficial | [Revista Off-line, março de 2026](https://ciencia.bambui.ifmg.edu.br/index.php/revista-off-line/marco-2026/inteligencia-artificial-e-o-desafio-da-informacao-justa) |
| Divulgação | [Post no Instagram](https://www.instagram.com/p/DWy1BzHkSLM/) |
| Documento original | [`artigos/divulgacao/assimetria-da-informacao.odt`](artigos/divulgacao/assimetria-da-informacao.odt) |
| Leitura no GitHub | [`artigos/divulgacao/assimetria-da-informacao.md`](artigos/divulgacao/assimetria-da-informacao.md) |

Para citar, use o [`CITATION.cff`](CITATION.cff). O GitHub oferece o botão
**Cite this repository** na barra lateral.

[↑ Voltar ao sumário](#sumário)

---

## Artigos

| Artigo | Disciplina | Formato | Páginas | Onde |
|---|---|---|---|---|
| Direito autoral em IAs generativas | Ética e Exercício Profissional | IEEE Conference | 5 | [`artigos/direito-autoral-ia/`](artigos/direito-autoral-ia/) |
| Assimetria da informação | Informática e Sociedade | IEEE Conference | — | [`artigos/assimetria-informacao/`](artigos/assimetria-informacao/) |
| Você sabia? IA e o desafio da informação justa | Divulgação científica | ODT + Markdown | 2 | [`artigos/divulgacao/`](artigos/divulgacao/) |

> [!NOTE]
> O rascunho inicial do artigo de Ética continua no repositório, em
> [`artigos/direito-autoral-ia/rascunho-deprecated/`](artigos/direito-autoral-ia/rascunho-deprecated/).
> Ele está marcado como deprecated e serve só como registro do ponto de partida.

[↑ Voltar ao sumário](#sumário)

---

## Estrutura

```text
info_society/
├── artigos/                              Os três trabalhos concluídos
│   ├── direito-autoral-ia/               Artigo IEEE de Ética + análise de fontes
│   │   └── rascunho-deprecated/          Rascunho inicial, superado
│   ├── assimetria-informacao/            Artigo, apresentação e seminário de IS
│   └── divulgacao/                       Texto publicado na Revista Off-line
├── disciplinas/
│   ├── etica-exercicio-profissional/
│   │   ├── notas/                        Resumos de aula e guia de estudos
│   │   ├── atividades/                   Trabalhos entregues e listas resolvidas
│   │   ├── material/                     PDFs do professor e Código de Ética da ACM
│   │   ├── latex/                        Fontes .tex, classe iftex2024 e .bib
│   │   ├── scripts/                      generate_diagrams.py
│   │   └── assets/                       Os 8 diagramas gerados pelo script
│   └── informatica-e-sociedade/
│       ├── material/                     Slides e leituras da disciplina
│       └── fontes/                       Artigos e notas técnicas de referência
├── templates/ieee-conference/            Classe IEEEtran e template em branco
└── .github/                              Workflows, dependabot, templates de issue
```

[↑ Voltar ao sumário](#sumário)

---

## Mapa

```mermaid
graph TD
    R["info_society"]

    R --> A["artigos/"]
    R --> D["disciplinas/"]
    R --> T["templates/"]
    R --> G[".github/"]

    A --> A1["direito-autoral-ia<br/>artigo IEEE, 5 pag"]
    A --> A2["assimetria-informacao<br/>artigo e apresentacao"]
    A --> A3["divulgacao<br/>ODT + Markdown"]
    A1 -.-> A1D["rascunho-deprecated"]

    D --> E["etica-exercicio-profissional"]
    D --> I["informatica-e-sociedade"]

    E --> E1["notas/"]
    E --> E2["atividades/"]
    E --> E3["latex/"]
    E --> E4["scripts/"]
    E4 -->|gera| E5["assets/<br/>8 diagramas PNG"]
    E1 -->|usa| E5
    E3 -->|latexmk| E6["3 PDFs"]

    A3 --> P["Revista Off-line<br/>IFMG Bambui, mar 2026"]
    I --> A2

    G --> G1["ci.yml<br/>ruff, diagramas, links"]
    G --> G2["latex.yml<br/>compila e publica PDFs"]

    classDef old fill:#f8d7da,stroke:#b02a37,color:#58151c
    classDef pub fill:#d1e7dd,stroke:#0f5132,color:#0a3622
    class A1D old
    class P pub
```

[↑ Voltar ao sumário](#sumário)

---

## Como usar

O repositório guarda documentos. Duas partes executam.

### Gerar os diagramas didáticos

O script produz os 8 PNG que o guia de estudos usa.

```bash
pip install matplotlib numpy
python3 disciplinas/etica-exercicio-profissional/scripts/generate_diagrams.py
```

<!-- TODO(img): docs/img/guia-de-estudos.png — captura do guia-de-estudos.md renderizado no GitHub, mostrando um dos diagramas gerados, largura 900px -->

### Compilar os documentos LaTeX

```bash
cd disciplinas/etica-exercicio-profissional/latex
latexmk -pdf atividade.tex
latexmk -c                          # remove os arquivos auxiliares
```

Instale a distribuição TeX antes:

```bash
sudo apt-get install -y --no-install-recommends \
  latexmk texlive-latex-base texlive-latex-recommended texlive-latex-extra \
  texlive-lang-portuguese texlive-fonts-recommended texlive-fonts-extra \
  texlive-science texlive-bibtex-extra biber
```

### Verificar os links

```bash
python3 .github/scripts/check_links.py --relative    # rápido, sem rede
python3 .github/scripts/check_links.py --external    # faz HEAD em cada URL
```

### Abrir os arquivos

| Tipo | Ferramenta |
|---|---|
| `.md` | O GitHub renderiza na página. Qualquer editor de texto serve |
| `.pdf` | Leitor de PDF do sistema |
| `.odt` | LibreOffice Writer ou editor compatível com OpenDocument |
| `.tex` | Compile com `latexmk` |

[↑ Voltar ao sumário](#sumário)

---

## Ferramentas

| Ferramenta | Uso |
|---|---|
| Python 3.12 | Script de diagramas e verificador de links |
| matplotlib, numpy | Desenho dos 8 diagramas didáticos |
| ruff 0.15.8 | Linter do Python |
| LaTeX (TeX Live) | Documentos com a classe institucional `iftex2024` |
| latexmk | Orquestra pdflatex e biber até as referências fecharem |
| IEEEtran | Classe dos artigos em formato de conferência |
| GitHub Actions | Lint, compilação LaTeX e verificação de links |

[↑ Voltar ao sumário](#sumário)

---

## Resultados verificados

O que está abaixo foi executado, não estimado.

| Verificação | Comando | Resultado |
|---|---|---|
| Lint do Python | `ruff check .` | `All checks passed!` |
| Diagramas | `generate_diagrams.py` | 8 PNG gerados |
| Links relativos | `check_links.py --relative` | 29 links, 0 quebrados |
| `atividade.tex` | `latexmk -pdf` | 14 páginas, 73,8 KB |
| `resumo_final.tex` | `latexmk -pdf` | 13 páginas, 72,3 KB |
| `exemplo_atividade.tex` | `latexmk -pdf` | 11 páginas, 139,4 KB |
| YAML dos workflows | `yaml.safe_load` | 4 arquivos, todos válidos |

> [!IMPORTANT]
> `manual_iftex2024.tex` **não compila**. Ele usa o pacote `minted`, que exige a
> flag `-shell-escape` e o `pygmentize` instalado. Esse arquivo é o manual da
> classe `iftex2024`, material de terceiros, e não faz parte do trabalho acadêmico.

[↑ Voltar ao sumário](#sumário)

---

## Contribuir

Correções são bem-vindas: erro de português, link quebrado, referência errada ou
documento que não compila. Leia o [`CONTRIBUTING.md`](CONTRIBUTING.md) antes de
abrir um pull request.

O conteúdo acadêmico já entregue e avaliado não muda. Ele registra o que foi
submetido na época.

Este projeto segue o [Código de Conduta](CODE_OF_CONDUCT.md). Para relatar um
problema de segurança ou de privacidade, leia o [`SECURITY.md`](SECURITY.md).

[↑ Voltar ao sumário](#sumário)

---

## Licença

O material de autoria própria está sob
[Creative Commons Attribution 4.0 International](LICENSE). Você pode compartilhar
e adaptar, inclusive comercialmente, desde que dê crédito.

O material de terceiros mantém a licença de origem. O arquivo
[`LICENSE`](LICENSE) lista item por item: a classe `IEEEtran` do IEEE, as classes
institucionais do IFMG, os slides dos docentes, os artigos de referência, o Código
de Ética da ACM e a ilustração do Freepik.

[↑ Voltar ao sumário](#sumário)

---

## Contato

**Henrique Augusto Gonçalves Fernandes**
Engenharia de Computação — IFMG Campus Bambuí
`0050718@academico.ifmg.edu.br`

[↑ Voltar ao sumário](#sumário)
