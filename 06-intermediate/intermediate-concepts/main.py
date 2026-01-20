import os

# Set your own key: get one free at https://newsapi.org and export NEWS_API_KEY
API_KEY = os.environ.get("NEWS_API_KEY", "")
BASE_URL = "https://newsapi.org/v2/everything"


# main.py - Todo el codigo en un archivo

"""
Sistema de análisis de noticias con APIs múltiples.
"""
# PEP 8: Configuracion centralizada . Constantes con Mayusculas con guiones bajos

API_TIMEOUT = 30
MAX_RETRIES = 3
DEFAULT_LENGUAGE = "es"  # PEP 8: Comillas dobles para strings


def clean_tex(text: str) -> str:
    """Limpia y normaliza texto.

    Procesa una cadena de texto eliminando espacios innecesarios y
    normalizando su formato para su posterior uso en el proyecto.

    Args:
        text: Cadena de texto a limpiar y normalizar. Puede ser una
            cadena vacía o None.

    Returns:
        Cadena de texto limpia y normalizada. Retorna una cadena vacía
        si el texto de entrada es None, vacío o contiene solo espacios.

    Raises:
        TypeError: Si el parámetro text no es de tipo str.

    Examples:
        >>> clean_tex("  Hola mundo  ")
        "Hola mundo"

        >>> clean_tex("")
        ""

        >>> clean_tex(None)
        ""

    Note:
        Esta función no modifica el texto original, sino que retorna
        una nueva cadena procesada.
    """
    if not text:
        return ""
    return text


# PEP 8: Doble lineas en blanco entre funciones para separar logicamente
def validate_api_key(api_key):
    """Valida que la API key tenga formato correcto"""
    return len(api_key) > 10 and api_key.isalnum()


# PEP 8: Funciones principales - agrupadas despues de utilidades
def fetch_news_from_api(api_name, querry):
    "Obtiene noticias de una API especifica"
    pass


def process_article_date(raw_data):
    """Procesa datos crudos de articulos"""
    pass


# Longitud de lineas: Maximo 88 caracteres (ruff default)
# Indentacion: 4 espacion, nunca tabs
# Nombres descriptivos: snake_case para funciones y variables
# Imports ordenados: estandr -> terceros -> locales
# Lineas en blanco: separar funciones y clases logicamente
# Comillas consistentes: Usas comillas dobles para strings




import urllib.request
import urllib.parse
import json


class NewsSystemError(Exception):
    """Error General en la app"""

    pass


class APIKeyError(NewsSystemError):
    """Error cuando la API KEY es invadalida"""

    pass


def newsapi_client(api_key, query, timeout=30, retries=3):
    query_string = urllib.parse.urlencode({"q": query, "apiKey": api_key})
    url = f"{BASE_URL}?{query_string}"
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            data = response.read().decode("utf-8")
            return json.loads(data)
    except urllib.error.HTTPError:
        raise APIKeyError("Ocurrio un error, no se puede acceder a la API KEY")

    return f"NewsAPI: {query} con timeout {timeout}"


def fetch_news(api_name, *args, **kwargs):
    """
    Funcion flexible para conextar con la API
    """

    base_config = {
        "timeout": 30,
        "retries": 3,
    }
    config = {
        **base_config,
        **kwargs,
    }

    api_clients = {
        "newapi": newsapi_client,
        "guardian": guardian_client,
    }

    client = api_clients[api_name]
    return client(*args, **config)


response_data = None
try:
    response_data = fetch_news("newapi", api_key=API_KEY, query="cybersecurity")
except APIKeyError as e:
    print(f"{e}")
if response_data:
    for article in response_data["articles"]:
        print(article["title"])
