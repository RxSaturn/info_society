# info_society

Materiais, atividades e trabalhos das disciplinas de **Informática e Sociedade** e
**Ética e Exercício Profissional** do curso de Engenharia de Computação do
Instituto Federal de Minas Gerais — Campus Bambuí.

O repositório reúne notas de aula, listas de exercícios, artigos em formato IEEE e o
texto de divulgação científica publicado a partir desse trabalho.

## Sumário

- [Publicado](#publicado)
- [Artigos](#artigos)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Mapa](#mapa)
- [Como abrir os arquivos](#como-abrir-os-arquivos)
- [Avisos de depreciação](#avisos-de-depreciação)
- [Licença e uso](#licença-e-uso)

## Publicado

### Você sabia? Inteligência Artificial e o desafio da informação justa

Texto de divulgação científica sobre assimetria da informação em decisões automatizadas
e sobre o Projeto de Lei 2338/2023. Saiu na **Revista Off-line** do Portal Ciência do
IFMG Bambuí, edição de março de 2026.

Autores: Henrique Augusto Gonçalves Fernandes, Marcus de Resende Chaves Scultori da Silva
e Mirelle Silva Vieira.

| Onde | Link |
|---|---|
| Publicação oficial | [ciencia.bambui.ifmg.edu.br](https://ciencia.bambui.ifmg.edu.br/index.php/revista-off-line/marco-2026/inteligencia-artificial-e-o-desafio-da-informacao-justa) |
| Divulgação no Instagram | [instagram.com/p/DWy1BzHkSLM](https://www.instagram.com/p/DWy1BzHkSLM/) |
| Documento original (ODT) | [`Divulgacao/Assimetria_da_Informacao.odt`](Divulgacao/Assimetria_da_Informacao.odt) |
| Transcrição em Markdown | [`Divulgacao/assimetria-da-informacao.md`](Divulgacao/assimetria-da-informacao.md) |

Detalhes e material de apoio em [`Divulgacao/`](Divulgacao/).

## Artigos

| Artigo | Disciplina | Formato | Arquivo |
|---|---|---|---|
| Direito autoral em IAs generativas | Ética e Exercício Profissional | IEEE Conference | [`Etica/Artigo/`](Etica/Artigo/) |
| Artigo — Informática e Sociedade | Informática e Sociedade | IEEE Conference | [`Final/`](Final/) |
| Trabalho de seminário 2025 | Informática e Sociedade | PDF | [`Trabalho Final/`](Trabalho%20Final/) |

## Estrutura do repositório

```text
info_society/
├── Divulgacao/                 Texto publicado na Revista Off-line (ODT, Markdown, imagem)
├── Docs/                       Notas de aula, atividades e listas de exercícios
│   ├── assets/                 Diagramas didáticos em PNG
│   ├── latex/                  Documentos LaTeX com a classe iftex2024
│   └── scripts/                Script Python que gera os diagramas
├── Etica/
│   ├── Artigo/                 Artigo final: Direito autoral em IAs generativas
│   └── Material/               PDFs de aula, código de ética da ACM e rascunho deprecated
├── Final/                      Artigo e apresentação de Informática e Sociedade
├── Material Aulas/             Slides e leituras de Informática e Sociedade
├── Trabalho Final/             Seminário de 2025, fontes e template IEEE
└── ifslides2024-main/          Template Beamer institucional do IFMG
```

## Mapa

```mermaid
graph TD
    R[info_society]

    R --> IS[Informática e Sociedade]
    R --> ET[Ética e Exercício Profissional]

    IS --> MA["Material Aulas/<br/>slides e leituras"]
    IS --> TF["Trabalho Final/<br/>seminário e fontes"]
    IS --> FI["Final/<br/>artigo e apresentação"]
    FI --> DV["Divulgacao/<br/>texto publicado"]

    ET --> DC["Docs/<br/>notas, listas, LaTeX"]
    ET --> EM["Etica/Material/<br/>PDFs de aula"]
    ET --> EA["Etica/Artigo/<br/>artigo IEEE final"]
    EM -.-> DEP["IEEE-conference-template-062824/<br/>DEPRECATED"]
    DEP -.->|substituído por| EA

    DV --> PUB["Revista Off-line<br/>IFMG Bambuí, março de 2026"]

    classDef old fill:#f8d7da,stroke:#b02a37,color:#58151c
    class DEP old
```

## Como abrir os arquivos

O repositório guarda documentos, não código executável.

| Tipo | Ferramenta |
|---|---|
| `.md` | Qualquer editor de texto. O GitHub renderiza direto na página. |
| `.pdf` | Leitor de PDF do sistema. |
| `.odt` | LibreOffice Writer, ou qualquer editor compatível com OpenDocument. |
| `.tex` | Compile com `latexmk`. |

Para compilar um documento LaTeX:

```bash
cd Docs/latex
latexmk -pdf atividade.tex
latexmk -c            # remove os arquivos auxiliares
```

Para gerar de novo os diagramas de `Docs/assets`:

```bash
pip install matplotlib numpy
python3 Docs/scripts/generate_diagrams.py
```

## Avisos de depreciação

> [!WARNING]
> O diretório `Etica/Material/artigo_etica/IEEE-conference-template-062824/` está
> **deprecated**. Ele guarda o rascunho inicial do artigo de Ética, sob o título antigo
> "Copyright em IAs generativas". A versão final está em
> [`Etica/Artigo/`](Etica/Artigo/). Veja
> [`DEPRECATED.md`](Etica/Material/artigo_etica/IEEE-conference-template-062824/DEPRECATED.md)
> para o detalhamento.

## Licença e uso

Os trabalhos autorais deste repositório são material acadêmico dos autores citados em
cada documento. Cite a fonte ao reutilizar qualquer trecho.

Alguns arquivos vêm de terceiros e mantêm a licença de origem:

| Item | Origem |
|---|---|
| `IEEEtran.cls`, `IEEEtran_HOWTO.pdf`, templates de conferência | IEEE |
| `ifslides2024-main/` | Template institucional do IFMG, com `LICENSE` própria |
| `Docs/latex/iftex2024.cls` | Classe LaTeX institucional do IFMG |
| Slides e PDFs em `Material Aulas/` e `Etica/Material/` | Docentes das disciplinas |
| Ilustração em `Divulgacao/assets/` | Freepik, sob a licença do banco de imagens |
