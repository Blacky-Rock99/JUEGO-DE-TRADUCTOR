# =========================================
# 🎮 HABLA CORRECTO 🎮
# Juego de pronunciación español -> inglés
# =========================================

# INSTALAR:
# python3 -m pip install sounddevice scipy SpeechRecognition googletrans==4.0.0-rc1

import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
from googletrans import Translator
import random
import time

translator = Translator()

palabras = {
    "facil": [
        "gato", "perro", "casa", "agua", "libro",
        "sol", "luna", "mesa", "silla", "mano",
        "ojo", "flor", "pan", "leche", "pez"
    ],

    "medio": [
        "escuela", "ventana", "familia", "comida", "camino",
        "jardin", "pelicula", "ciudad", "zapato", "camisa",
        "amigo", "maestra", "cocina", "puerta", "trabajo",
        "tienda", "dinero", "musica", "animal", "doctor"
    ],

    "dificil": [
        "computadora", "biblioteca", "murcielago", "refrigerador",
        "mariposa", "electricidad", "aeropuerto", "universidad",
        "helicoptero", "supermercado", "hospital", "tecnologia",
        "pronunciacion", "traduccion", "matematicas", "experimento",
        "responsabilidad", "comunicacion", "oportunidad", "imaginacion",
        "desarrollo", "conocimiento", "naturaleza", "investigacion",
        "temperatura", "velocidad", "dirección", "educacion",
        "creatividad", "aplicacion"
    ]
}

mensajes_correcto = [
    "🎉 ¡Excelente!",
    "🔥 ¡Muy buena pronunciación!",
    "🚀 ¡Vas subiendo de nivel!",
    "⭐ ¡Correcto!",
    "😎 ¡Lo hiciste genial!"
]

mensajes_error = [
    "❌ No fue correcto, intenta concentrarte.",
    "😅 Casi, pero no era esa palabra.",
    "📚 Sigue practicando.",
    "🎤 Intenta hablar más claro la próxima vez."
]


def traducir_palabra(palabra):
    traduccion = translator.translate(palabra, src="es", dest="en")
    return traduccion.text.lower()


def grabar_voz():
    duracion = 4
    frecuencia = 44100

    print("\n🎤 HABLA AHORA...")
    audio = sd.rec(
        int(duracion * frecuencia),
        samplerate=frecuencia,
        channels=1,
        dtype="int16"
    )

    sd.wait()
    write("voz.wav", frecuencia, audio)
    print("✅ Grabación completada.")


def reconocer_voz():
    recognizer = sr.Recognizer()

    with sr.AudioFile("voz.wav") as source:
        audio = recognizer.record(source)

    try:
        texto = recognizer.recognize_google(audio, language="en-US")
        return texto.lower()

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        print("❌ Error de conexión con Google Speech Recognition.")
        return ""


def pantalla_inicio():
    print("\n")
    print("====================================")
    print("🎮      HABLA CORRECTO      🎮")
    print("====================================")
    print("🇪🇸 Español  ➜  🇺🇸 Inglés")
    print("🎤 Practica tu pronunciación")
    print("⭐ Gana puntos y supera el reto")
    print("====================================")
    print("\n📌 INSTRUCCIONES:")
    print("1. Verás una palabra en español.")
    print("2. Debes decir su traducción en inglés.")
    print("3. Si aciertas, ganas puntos.")
    print("4. Si fallas, pierdes una vida.")
    print("5. La última palabra vale doble.\n")
    print("🚀 ¡Bienvenido al nuevo reto de pronunciación!")

def seleccionar_dificultad():
    print("🎯 Elige dificultad:")
    print("1. Fácil")
    print("2. Medio")
    print("3. Difícil")

    opcion = input("\n👉 Opción: ")

    if opcion == "1":
        return "facil", 5

    elif opcion == "2":
        return "medio", 7

    elif opcion == "3":
        return "dificil", 10

    else:
        print("⚠️ Opción inválida. Se seleccionó Fácil.")
        return "facil", 5


def jugar():
    pantalla_inicio()

    dificultad, rondas = seleccionar_dificultad()

    puntos = 0
    vidas = 3

    print("\n⏳ Preparando juego...")
    time.sleep(1)

    lista_palabras = random.sample(palabras[dificultad], rondas)

    for numero_ronda, palabra in enumerate(lista_palabras, start=1):

        if vidas <= 0:
            break

        respuesta_correcta = traducir_palabra(palabra)

        print("\n====================================")
        print("🎮 RONDA:", numero_ronda, "de", rondas)
        print("🇪🇸 PALABRA:", palabra)
        print("💡 Pista: empieza con la letra:", respuesta_correcta[0].upper())
        print("❤️ Vidas:", vidas)
        print("⭐ Puntos:", puntos)

        if numero_ronda == rondas:
            print("🔥 FINAL BOSS WORD 🔥")
            print("Esta palabra vale doble.")

        print("====================================")

        input("\nPresiona ENTER para grabar...")

        grabar_voz()
        respuesta_usuario = reconocer_voz()

        print("\n🗣️ Tú dijiste:", respuesta_usuario)
        print("✅ Traducción correcta:", respuesta_correcta)

        puntos_ronda = 10

        if numero_ronda == rondas:
            puntos_ronda = 20

        if respuesta_usuario == respuesta_correcta:
            print(random.choice(mensajes_correcto))
            print("+", puntos_ronda, "puntos")
            puntos += puntos_ronda

        elif respuesta_correcta in respuesta_usuario:
            print("👍 Casi correcto.")
            print("+", int(puntos_ronda / 2), "puntos")
            puntos += int(puntos_ronda / 2)

        else:
            print(random.choice(mensajes_error))
            vidas -= 1

        time.sleep(1)

    print("\n")
    print("====================================")
    print("🏁 FIN DEL JUEGO")
    print("====================================")
    print("🎯 Dificultad:", dificultad)
    print("⭐ Puntaje final:", puntos)
    print("❤️ Vidas restantes:", vidas)

    if puntos >= 90:
        print("👑 Rango: ENGLISH MASTER")

    elif puntos >= 60:
        print("🏆 Rango: GREAT SPEAKER")

    elif puntos >= 30:
        print("😊 Rango: GOOD STUDENT")

    else:
        print("📚 Rango: KEEP PRACTICING")

    print("====================================")


jugar()