import spacy

# 1. Cargamos el cerebro de la computadora (en inglés o español)
nlp = spacy.load("en_core_web_sm")

# 2. Abrimos el libro
with open("libro.txt", "r", encoding="utf-8") as f:
    texto_sucio = f.read()

# 3. Función de limpieza (quita basura y normaliza)
def limpiar(texto):
    doc = nlp(texto.lower()) # Todo a minúsculas
    # Filtramos: quitamos palabras comunes (stop words) y signos de puntuación
    tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]
    return " ".join(tokens)

# 4. Ejecutamos la limpieza
texto_limpio = limpiar(texto_sucio)

# 5. Guardamos el resultado
with open("libro_limpio.txt", "w", encoding="utf-8") as f:
    f.write(texto_limpio)

print("¡Libro procesado con éxito!")