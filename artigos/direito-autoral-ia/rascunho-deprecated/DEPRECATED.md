# Diretório deprecated

> [!WARNING]
> Todo o conteúdo deste diretório está **deprecated**. Ele não representa a versão
> final do artigo. Não use estes arquivos como referência.

## Onde está a versão final

O artigo foi concluído e entregue como **"Direito autoral em IAs generativas"**.

**Versão final:** [`artigos/direito-autoral-ia/direito-autoral-em-ias-generativas.pdf`](../direito-autoral-em-ias-generativas.pdf)

## Por que este diretório continua aqui

Os arquivos ficam no repositório como registro do rascunho e do template de partida.
Eles mostram o ponto inicial do trabalho.

| Arquivo | O que é |
|---|---|
| `IEEE-conference-template-062824_2.tex` | Rascunho LaTeX, sob o título antigo "Copyright em IAs generativas" |
| `IEEE-conference-template-062824_2.pdf` | Compilação do rascunho |
| `IEEE-conference-template-062824.pdf` | Template IEEE original, sem edição |
| `IEEEtran.cls` | Classe LaTeX do template IEEE |
| `IEEEtran_HOWTO.pdf` | Manual da classe IEEEtran |
| `fig1.png` | Figura de exemplo do template |

## O que mudou entre o rascunho e a versão final

- O título passou de "Copyright em IAs generativas" para "Direito autoral em IAs generativas".
- Os blocos de autor deixaram os campos de exemplo do template e receberam os dados reais
  do Departamento de Engenharia e Computação do IFMG.
- O referencial teórico ganhou as seções de funcionamento dos modelos generativos,
  direito autoral e fair use.
- A análise crítica passou a ter uma seção por autor.
- A conclusão, os agradecimentos e as referências foram concluídos.

## Artefatos removidos

Os arquivos auxiliares do LaTeX saíram do controle de versão. Eles são gerados de novo
a cada compilação: `.aux`, `.fdb_latexmk`, `.fls`, `.log`, `.synctex`, `.synctex.gz`.
O `.gitignore` na raiz impede que eles voltem. Para limpá-los localmente, use:

```bash
latexmk -c
```
