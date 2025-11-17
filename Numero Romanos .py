"""
Ejemplo de TDD para la función convert_number(n).

Requerimiento: convert_number("XX") -> "20"
Se asume que n es un número romano válido en notación estándar
(I, V, X, L, C, D, M con restas tipo IV, IX, XL, XC, CD, CM).

Ciclo TDD (ejemplo de cómo se desarrolló):
1. RED:
   - Crear test_iii_returns_3 esperando "3" y ver cómo falla.
2. GREEN:
   - Implementar la versión mínima de convert_number para que pase.
3. REFACTOR:
   - Generalizar el algoritmo para soportar más casos.

4. Repetir con:
   - X -> "10"
   - XX -> "20"
   - Casos con resta: IV, IX
   - Casos mixtos: XIV, XIX, XLII, XCIX, MCMXC, MMXXV
   - Casos borde: minúsculas, carácter inválido, etc.
"""

import unittest

# Diccionario de valores de símbolos romanos
_ROMAN_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def convert_number(n: str) -> str:
    """
    Convierte un número romano (cadena) a su valor decimal (también cadena).

    Ejemplos:
        convert_number("III") -> "3"
        convert_number("XX")  -> "20"
        convert_number("IV")  -> "4"

    Lanza:
        ValueError si contiene caracteres no válidos.
    """
    if not isinstance(n, str) or not n:
        raise ValueError("La entrada debe ser una cadena no vacía con números romanos.")

    # Normalizar a mayúsculas para aceptar "xx", "iv", etc.
    roman = n.upper()

    # Validar caracteres
    for ch in roman:
        if ch not in _ROMAN_VALUES:
            raise ValueError(f"Carácter romano inválido: {ch}")

    total = 0
    i = 0
    while i < len(roman):
        value = _ROMAN_VALUES[roman[i]]

        # Si hay un símbolo a la derecha y es mayor, se aplica la regla de resta
        if i + 1 < len(roman):
            next_value = _ROMAN_VALUES[roman[i + 1]]
            if value < next_value:
                total += next_value - value
                i += 2
                continue

        total += value
        i += 1

    return str(total)


class TestConvertNumber(unittest.TestCase):
    # --- PRIMEROS CASOS (ciclo TDD básico) ---

    def test_iii_returns_3(self):
        """Caso base simple (RED -> GREEN): III -> 3"""
        self.assertEqual(convert_number("III"), "3")

    def test_x_returns_10(self):
        """Siguiente caso simple: X -> 10"""
        self.assertEqual(convert_number("X"), "10")

    def test_xx_returns_20(self):
        """Requerimiento explícito: XX -> 20"""
        self.assertEqual(convert_number("XX"), "20")

    # --- CASOS CON REGLA DE RESTA (IV, IX, etc.) ---

    def test_iv_returns_4(self):
        self.assertEqual(convert_number("IV"), "4")

    def test_ix_returns_9(self):
        self.assertEqual(convert_number("IX"), "9")

    def test_xl_returns_40(self):
        self.assertEqual(convert_number("XL"), "40")

    def test_xc_returns_90(self):
        self.assertEqual(convert_number("XC"), "90")

    def test_cd_returns_400(self):
        self.assertEqual(convert_number("CD"), "400")

    def test_cm_returns_900(self):
        self.assertEqual(convert_number("CM"), "900")

    # --- CASOS MIXTOS MÁS COMPLEJOS ---

    def test_xiv_returns_14(self):
        self.assertEqual(convert_number("XIV"), "14")

    def test_xix_returns_19(self):
        self.assertEqual(convert_number("XIX"), "19")

    def test_xlii_returns_42(self):
        self.assertEqual(convert_number("XLII"), "42")

    def test_xcix_returns_99(self):
        self.assertEqual(convert_number("XCIX"), "99")

    def test_mcmxc_returns_1990(self):
        """Ejemplo clásico: MCMXC -> 1990"""
        self.assertEqual(convert_number("MCMXC"), "1990")

    def test_mmxxv_returns_2025(self):
        """Ejemplo moderno: MMXXV -> 2025"""
        self.assertEqual(convert_number("MMXXV"), "2025")

    # --- CASOS BORDE / ROBUSTEZ ---

    def test_lowercase_input(self):
        """Debe aceptar minúsculas convirtiéndolas internamente."""
        self.assertEqual(convert_number("xx"), "20")
        self.assertEqual(convert_number("xiv"), "14")

    def test_invalid_character_raises_value_error(self):
        with self.assertRaises(ValueError):
            convert_number("AX")

    def test_empty_string_raises_value_error(self):
        with self.assertRaises(ValueError):
            convert_number("")

    def test_non_string_raises_value_error(self):
        with self.assertRaises(ValueError):
            convert_number(123)  # type: ignore


if __name__ == "__main__":
    # Ejecuta todos los tests si se corre el archivo directamente
    unittest.main()
