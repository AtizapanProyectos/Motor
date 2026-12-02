import openai
from django.conf import settings

# Configurar la API Key de OpenAI
openai.api_key = settings.OPENAI_API_KEY


def generar_respuesta(prompt, model="gpt-4", max_tokens=150):
    """
    Genera una respuesta usando el modelo de OpenAI.
    :param prompt: El mensaje del usuario.
    :param model: El modelo a usar (por defecto es GPT-4).
    :param max_tokens: Longitud máxima de la respuesta generada.
    :return: La respuesta generada por el modelo.
    """
    try:
        # Llamar a la API de OpenAI
        response = openai.ChatCompletion.create(
            model=model,
            messages=[
                {"role": "system", "content": "Eres un asistente útil."},
                {"role": "user", "content": prompt},
            ],
            max_tokens=max_tokens,
            temperature=0.7,  # Controlar la creatividad de la respuesta
        )

        # Extraer la respuesta generada
        respuesta = response["choices"][0]["message"]["content"].strip()
        return respuesta
    except Exception as e:
        print(f"Error al generar la respuesta: {e}")
        return "Lo siento, hubo un error al procesar tu solicitud."
