import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib

# 1. Cargamos el cerebro (usamos el español si tu libro es en español)
nlp = spacy.load("en_core_web_sm") 

def limpiar_texto(texto):
    doc = nlp(texto.lower())
    tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]
    return " ".join(tokens)

# 2. Leer el libro y dividirlo por párrafos o líneas para tener "muestras"
with open("libro.txt", "r", encoding="utf-8") as f:
    lineas = f.readlines()

# Limpiamos cada línea
textos_limpios = [limpiar_texto(l) for l in lineas if l.strip() != ""]

# 3. VECTORIZACIÓN (Convertir texto a números)
# Usamos TF-IDF
vectorizador = TfidfVectorizer()
vectores = vectorizador.fit_transform(textos_limpios)

# 4. Guardar los resultados
# Guardamos el vectorizador para usarlo después en tu API de Flask
joblib.dump(vectorizador, "vectorizador.pkl")

print(f"¡Libro vectorizado! Tamaño de la matriz: {vectores.shape}")