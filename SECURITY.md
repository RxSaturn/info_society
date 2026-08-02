# Política de segurança

Este repositório guarda documentos acadêmicos. Ele não distribui software em
produção e não tem versões liberadas.

## Superfície de risco

Existe um único arquivo executável:

```text
disciplinas/etica-exercicio-profissional/scripts/generate_diagrams.py
```

O script gera imagens PNG com `matplotlib`. Ele não faz rede, não lê entrada do
usuário e não grava fora de
`disciplinas/etica-exercicio-profissional/assets/`.

Os documentos LaTeX compilam com `latexmk`. Compile fonte LaTeX de terceiros só
em sandbox. O TeX executa código durante a compilação.

## Versões suportadas

| Versão | Suporte |
|---|---|
| `main` | sim |
| Qualquer commit anterior | não |

Só o estado atual da branch `main` recebe correção.

## Como relatar

Não abra issue pública para problema de segurança ou de privacidade.

Use o relato privado de vulnerabilidade do GitHub:

1. Vá em **Security** no repositório.
2. Clique em **Report a vulnerability**.

Ou escreva para: `0050718@academico.ifmg.edu.br`

Descreva o problema, o arquivo afetado e como reproduzir. Eu respondo em até
15 dias.

## Dados pessoais

Se algum documento expõe dado pessoal seu por engano, escreva no e-mail acima.
Eu removo o dado e reescrevo o documento afetado.

Remoção do histórico do git exige reescrita de histórico. Isso quebra qualquer
clone existente, então avalio caso a caso e aviso antes.
