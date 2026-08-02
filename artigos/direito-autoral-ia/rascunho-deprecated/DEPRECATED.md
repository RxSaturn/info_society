# Rascunho deprecated

> [!WARNING]
> Este diretório guarda o rascunho inicial do artigo. Ele **não** é a versão final.
> Não use este texto como referência.

## Versão final

O artigo foi concluído e entregue como **"Direito autoral em IAs generativas"**.

**Leia:** [`direito-autoral-em-ias-generativas.pdf`](../direito-autoral-em-ias-generativas.pdf)

## O que sobrou aqui

| Arquivo | O que é |
|---|---|
| `rascunho.tex` | Fonte LaTeX do rascunho, sob o título antigo "Copyright em IAs generativas" |

O diretório mantém só a fonte. Ela registra o ponto de partida do trabalho.

## Como compilar o rascunho

A classe `IEEEtran.cls` não fica mais neste diretório. Existe uma cópia única em
`templates/ieee-conference/`. Aponte o `TEXINPUTS` para ela:

```bash
cd artigos/direito-autoral-ia/rascunho-deprecated
TEXINPUTS=../../../templates/ieee-conference: latexmk -pdf rascunho.tex
```

## O que mudou entre o rascunho e a versão final

- O título passou de "Copyright em IAs generativas" para "Direito autoral em IAs generativas".
- Os blocos de autor deixaram os campos de exemplo do template. Eles receberam os dados
  reais do Departamento de Engenharia e Computação do IFMG.
- O referencial teórico ganhou as seções de funcionamento dos modelos generativos,
  direito autoral e fair use.
- A análise crítica passou a ter uma seção por autor.
- A conclusão, os agradecimentos e as referências foram concluídos.

## O que foi removido deste diretório

| Arquivo | Tamanho | Motivo |
|---|---|---|
| `IEEEtran_HOWTO.pdf` | 656 KB | Manual do IEEE, baixável do CTAN. Nada aqui o referencia |
| `IEEEtran.cls` | 284 KB | Cópia duplicada. A única cópia vive em `templates/ieee-conference/` |
| `IEEE-conference-template-062824.pdf` | 152 KB | Template IEEE em branco, sem edição |
| `IEEE-conference-template-062824_2.pdf` | 60 KB | Saída de compilação do rascunho. `latexmk` a gera de novo |
| `fig1.png` | 16 KB | Figura de amostra do template. Nenhum documento a usa |
| 6 arquivos auxiliares LaTeX | 195 KB | `.aux`, `.fls`, `.fdb_latexmk`, `.log`, `.synctex`, `.synctex.gz` |

Tudo continua no histórico do git. Para recuperar qualquer um:

```bash
git log --oneline --diff-filter=D -- '*IEEEtran_HOWTO.pdf'
git checkout <commit-anterior> -- <caminho-do-arquivo>
```
