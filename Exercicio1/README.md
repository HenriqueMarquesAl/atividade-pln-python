# Exercício 1 — Processamento e Limpeza de Dados Textuais

## Objetivo

Este exercício tem como objetivo aplicar técnicas básicas de Processamento de Linguagem Natural (PLN) para limpar e preparar textos para análise.

## Descrição da atividade

Foram criados comentários fictícios de clientes sobre produtos de uma loja. Em seguida, foi realizado o pré-processamento desses textos utilizando a biblioteca NLTK em Python.

## Etapas realizadas

1. **Conversão para minúsculas (lowercase)**
   Todo o texto foi convertido para letras minúsculas para padronizar os dados.

2. **Remoção de pontuação**
   Caracteres como vírgulas e pontos foram removidos do texto.

3. **Remoção de stopwords**
   Palavras muito comuns da língua portuguesa, como "e", "de", "para", foram removidas, pois não agregam valor à análise.

4. **Stemming**
   Foi utilizado o algoritmo RSLPStemmer para reduzir as palavras à sua raiz.

## Exemplo

Texto original:
Os armários chegaram com defeito e demoraram muito para entregar.

Texto processado:
['armári', 'cheg', 'defeit', 'demor', 'entreg']

## Conclusão

O pré-processamento de texto é uma etapa fundamental em projetos de Processamento de Linguagem Natural, pois prepara os dados para análises posteriores, como classificação de sentimentos, mineração de texto e modelagem de tópicos.
