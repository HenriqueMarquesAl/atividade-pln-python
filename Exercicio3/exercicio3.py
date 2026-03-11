from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

textos = [
"A entrega atrasou muito e o produto chegou danificado",
"O atendimento ao cliente foi excelente",
"A qualidade do produto é muito boa",
"O produto veio com defeito",
"O prazo de entrega foi muito longo",
"A embalagem chegou amassada",
"O atendimento resolveu meu problema rapidamente",
"O material do produto é resistente",
"A entrega demorou mais do que o esperado",
"O produto quebrou depois de poucos dias",
"O suporte ao cliente foi muito eficiente",
"A qualidade da embalagem poderia ser melhor",
"O produto superou minhas expectativas",
"O prazo de entrega foi cumprido",
"O atendimento foi muito educado"
]

vectorizer = CountVectorizer(stop_words='english')

X = vectorizer.fit_transform(textos)

lda = LatentDirichletAllocation(n_components=3, random_state=42)

lda.fit(X)

palavras = vectorizer.get_feature_names_out()

for i, topic in enumerate(lda.components_):

    print(f"\nTópico {i+1}")

    top_palavras = [palavras[j] for j in topic.argsort()[-5:]]

    print("Palavras principais:", top_palavras)