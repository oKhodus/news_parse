from deep_translator import GoogleTranslator
import time

def translate_list(texts):
    translated_texts = []
    for text in texts:
        translated_texts.append(GoogleTranslator(source='en', target='uk').translate(text))
        time.sleep(0.5)
    return translated_texts
