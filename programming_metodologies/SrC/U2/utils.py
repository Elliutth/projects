"""
    utileria de limpieza y resumen
"""

def to_mxn(valor, tasa: float = 18.58) -> float:
    """
    convierte "valor" a MXN
    multiplicando por "tasa"
    """
    return float(valor)*float(tasa)

def clean_str(s_txt: str):
    """
        Limpiar espacios y capitaliza.0
    """
return " ".join(s_txt.strip().title().split())
