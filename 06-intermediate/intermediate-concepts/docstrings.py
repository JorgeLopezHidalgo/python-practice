"""
Explicacion de docstrings.

prompt para generar docstring: 

Genera un docstring completo en español siguiendo PEP 257 para esta función. Incluyendo descripción, parámetros, retorno, excepciones y ejemplos.



"""


import string


def ejemplo_sin_docstring():
    return "Hola mundo!"


def ejemplo_con_docstring()-> str:
    """
    DESCRIPCION
    ARGS
    RETURNS
    EXCEPTIONS
    EXAMPLES
    """
    return "Hola mundo!"


# print(ejemplo_de_docstring.__doc__)
# help(ejemplo_de_docstring)
