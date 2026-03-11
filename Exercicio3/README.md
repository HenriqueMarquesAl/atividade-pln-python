# Exercício 3 – Modelagem de Tópicos com LDA

## Descrição

Este exercício demonstra uma aplicação simples de **Processamento de Linguagem Natural (PLN)** utilizando **Modelagem de Tópicos**.
O objetivo é identificar automaticamente os principais assuntos presentes em um conjunto de comentários de clientes.

Para isso foi utilizado o algoritmo **LDA (Latent Dirichlet Allocation)** da biblioteca **Scikit-learn**.

## Bibliotecas utilizadas

* sklearn.feature_extraction.text
* sklearn.decomposition

## Como o código funciona

### 1. Conjunto de textos

Foi criada uma lista contendo diversos comentários simulando avaliações de clientes sobre produtos, entrega e atendimento.

### 2. Vetorização do texto

Foi utilizado o **CountVectorizer** para transformar os textos em uma matriz numérica baseada na frequência das palavras.

Também foi utilizado:

stop_words='english'

para remover palavras muito comuns que não agregam significado ao modelo.

### 3. Aplicação do LDA

O algoritmo **LatentDirichletAllocation (LDA)** foi aplicado para identificar padrões e agrupar palavras que aparecem frequentemente juntas.

Configuração utilizada:

* n_components = 3 → define que o modelo irá gerar **3 tópicos**
* random_state = 42 → garante reprodutibilidade dos resultados

### 4. Extração das palavras principais

Para cada tópico identificado, o programa seleciona as **5 palavras mais relevantes** que ajudam a representar aquele tema.

## Saída do programa

O programa imprime no terminal algo semelhante a:

Tópico 1
Palavras principais: [...]

Tópico 2
Palavras principais: [...]

Tópico 3
Palavras principais: [...]

Cada conjunto de palavras representa um **tema predominante nos comentários analisados**.

## Objetivo do exercício

Este exercício tem como objetivo demonstrar:

* Pré-processamento de texto
* Vetorização de dados textuais
* Identificação automática de tópicos
* Uso básico de Machine Learning aplicado a texto

## Tecnologias utilizadas

* Python
* Scikit-learn
* Processamento de Linguagem Natural (PLN)
