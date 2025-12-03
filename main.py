import pyttsx3

engine = pyttsx3.init()
engine.say("Hello, welcome to the text-to-speech demo!")

# RATE
rate = engine.getProperty("rate")  # getting details of current speaking rate
print(rate)  # printing current voice rate
engine.setProperty("rate", 125)  # setting up new voice rate

# VOLUME
volume = engine.getProperty("volume")  # getting to know current volume level (min=0 and max=1)
print(volume)  # printing current volume level
engine.setProperty("volume", 1.0)  # setting up volume level  between 0 and 1

engine.runAndWait()

peticion = input("¿Qué quieres que diga el programa?: ")

tutorial_1 = """1. Cómo hacerte el peinado perfecto “recién levantado”

                    Despiértate.

                    Mira al espejo.

                    Observa ese pelo levantado, torcido y con identidad propia.

                    Di: “¡Listo, tendencia del 2025!”"""

tutorial_2 = """2. Cómo no olvidar las llaves nunca más

                    Busca las llaves.

                    No las encuentras.

                    Pánico.

                    Descubres que estaban en el bolsillo desde el inicio.

                    Repite el proceso mañana."""

tutorial_3 = """3. Cómo cocinar pasta sin fallar

                Pon agua a hervir.

                Espera.

                Sigue esperando.

                Cuando pierdas la paciencia, la pasta se pegará.

                La comes igual porque sabe rica."""

tutorial_4 = """4. Cómo ordenar tu cuarto en 10 segundos

                Toma todo lo que está fuera de lugar.

                Mételo en un cajón.

                Si no cabe, mételo debajo de la cama.

                ¡Listo! (La ilusión del orden.)"""

tutorial_5 = """5. Cómo impresionar a alguien con tus habilidades tecnológicas

                Apaga y prende el router.

                Mira a tu público con cara de experto.

                Di: “Era un conflicto de red en el protocolo interno”.

                Aplausos garantizados."""

tutorial_6 = """6. Cómo sobrevivir a una reunión aburrida

                Abre tu cuaderno.

                Dibuja garabatos.

                Finge que estás tomando notas importantes.

                Nadie notará la diferencia."""

tutorial_7 = """7.Como hacer que pablo hable

                Escribe un código en python.

                Usa la librería pyttsx3.

                Ejecuta el programa.

                Escucha cómo cobra vida."""

if peticion == "tutorial 1":
    engine.say(tutorial_1)
    engine.runAndWait()
elif peticion == "tutorial 2":
    engine.say(tutorial_2)
    engine.runAndWait()
elif peticion == "tutorial 3":
    engine.say(tutorial_3)
    engine.runAndWait()
elif peticion == "tutorial 4":      
    engine.say(tutorial_4)
    engine.runAndWait()
elif peticion == "tutorial 5":
    engine.say(tutorial_5)
    engine.runAndWait()
elif peticion == "tutorial 6":
    engine.say(tutorial_6)
    engine.runAndWait()
elif peticion == "tutorial 7":
    engine.say(tutorial_7)
    engine.runAndWait()
else:
    engine.say("Lo siento, no tengo ese tutorial.")
    engine.runAndWait()