import nltk
import string
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer

nltk.download('stopwords')
nltk.download('rslp')

stop_words = set(stopwords.words('portuguese'))
stemmer = RSLPStemmer()

comentarios = [
"Os armários chegaram com defeito e demoraram muito para entregar.",
"A qualidade da madeira é muito boa, gostei bastante.",
"O sofá veio com risco e o atendimento demorou para responder.",
"Entrega rápida e produto excelente.",
"A mesa veio com parafuso faltando e manual confuso."
]

def limpar_texto(texto):
    texto = texto.lower()
    texto = texto.translate(str.maketrans('', '', string.punctuation))
    
    palavras = texto.split()
    
    palavras = [p for p in palavras if p not in stop_words]
    
    palavras = [stemmer.stem(p) for p in palavras]
    
    return palavras

print("Texto original vs texto processado:\n")

for comentario in comentarios:
    print("Original:", comentario)
    print("Processado:", limpar_texto(comentario))
    print()