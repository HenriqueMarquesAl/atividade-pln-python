from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from deep_translator import GoogleTranslator

analyzer = SentimentIntensityAnalyzer()

comentarios = [
"Esse produto é excelente, gostei muito da qualidade.",
"O atendimento foi péssimo e demorou muito.",
"O produto chegou dentro do prazo.",
"A qualidade do material é incrível.",
"A entrega atrasou e o produto veio com defeito."
]

for comentario in comentarios:

    traducao = GoogleTranslator(source='pt', target='en').translate(comentario)

    score = analyzer.polarity_scores(traducao)

    if score['compound'] >= 0.05:
        sentimento = "Positivo"
    elif score['compound'] <= -0.05:
        sentimento = "Negativo"
    else:
        sentimento = "Neutro"

    print("Comentário:", comentario)
    print("Tradução:", traducao)
    print("Sentimento:", sentimento)
    print("Score:", score)
    print("-" * 40)