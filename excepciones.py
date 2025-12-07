class NotaInvalidaError(Exception):
    """Excepción para notas que no son números"""
    pass

class RangoInvalidoError(Exception):
    """Excepción para notas que no son del rango 1-10"""
    pass