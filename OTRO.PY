import sounddevice as sd 
import scipy.io.wavfile as wav
import speech_recognition as sr 
import numpy as np
from googletrans import Translator
import random

#configuraciones
duration = 4 
sample_rate = 44100

#creacion de niveles del juego
words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}
#menu del juego
while True:
    print("==========================")
    print("Bienvenido al juego de pronunciación")
    dificultad = input("Selecciona el nivel de dificultad (facil,medio, dificil):").lower()
    if dificultad in words_by_level:
        lista_palabras_por_nivel= words_by_level[dificultad]
        palabra_seleccionada=random.choice(lista_palabras_por_nivel)
        print(f"Como se dice : {palabra_seleccionada} en ingles ")
        break
    else:
        print("El nivel seleccionado no es valido. Por favor, elige entre facil, medio o dificil.")



#grabacion de audio
print("Habla ahora...")
recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate,channels=1, dtype='int16')
sd.wait()

#guardar el audio grabado
wav.write("grabacion.wav", sample_rate, recording)
print("Audio guardado como grabacion.wav")

#reconocimiento de voz
print("Reconociendo...")
recognizer = sr.Recognizer()
translator = Translator()
with sr.AudioFile("grabacion.wav") as source:
    audio= recognizer.record(source)

try:
    text= recognizer.recognize_google(audio, language="en-US")
    palabra_traducida= translator.translate(palabra_seleccionada, src='es', dest='en').text
    if palabra_traducida.lower() == text.lower():
        print("¡Correcto! Has pronunciado la palabra correctamente.")
    else:
        print(f"¡Incorrecto! La palabra correcta es: {palabra_traducida}")
        
    print("Tu has dicho: " + text)
except sr.UnknownValueError:
    print("No se pudo entender el audio vocaliza mejor")

except sr.RequestError as e:
    print(f"Error al solicitar resultados del servicio de reconocimiento de voz; {e}")