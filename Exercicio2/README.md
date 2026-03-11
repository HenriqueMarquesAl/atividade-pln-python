# Exercício 2 — Análise de Sentimento

## Objetivo

Este exercício tem como objetivo aplicar técnicas de **Processamento de Linguagem Natural (PLN)** para identificar o sentimento presente em comentários de clientes.

A análise de sentimento busca classificar textos como **positivos, negativos ou neutros**, permitindo entender a opinião dos usuários sobre um produto ou serviço.

## Tecnologias Utilizadas

* Python
* VaderSentiment
* Deep Translator

## Descrição da Atividade

Foram criados comentários fictícios simulando avaliações de clientes sobre produtos e serviços. Esses comentários foram analisados utilizando o algoritmo **VADER (Valence Aware Dictionary and sEntiment Reasoner)**, que calcula a polaridade emocional de um texto.

Como o VADER foi originalmente desenvolvido para **textos em inglês**, foi utilizada uma etapa de **tradução automática do português para inglês** antes da análise de sentimento.

## Etapas do Processo

1. Criação de comentários fictícios de clientes.
2. Tradução automática dos comentários para o inglês.
3. Análise de sentimento utilizando o modelo VADER.
4. Classificação dos comentários em:

   * Positivo
   * Negativo
   * Neutro

## Exemplo de Comentário

Comentário original:

```
Esse produto é excelente, gostei muito da qualidade.
```

Tradução:

```
This product is excellent, I really liked the quality.
```

Resultado da análise:

```
Sentimento: Positivo
```

## Estrutura do Código

O código realiza as seguintes operações:

* Recebe uma lista de comentários
* Traduz os textos para inglês
* Aplica o analisador de sentimento VADER
* Exibe o resultado da análise no terminal

## Conclusão

A análise de sentimento é uma técnica importante dentro do Processamento de Linguagem Natural, pois permite extrair informações relevantes a partir de opiniões de usuários.

Esse tipo de abordagem é amplamente utilizado em:

* avaliações de produtos
* redes sociais
* análise de feedback de clientes
* monitoramento de reputação de marcas
