"""Pruebas automatizadas de seguridad básica: ausencia de secretos expuestos y .gitignore."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]

PATRONES_SECRETOS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?:NVD_API_KEY|INEGI_DENUE_TOKEN)\s*=\s*['\"][0-9a-fA-F-]{16,}['\"]"),
]


class TestSeguridadRepositorio(unittest.TestCase):
    """Verifica controles mínimos de seguridad en el repositorio."""

    def test_gitignore_protege_secretos_y_temporales(self):
        gi = (RAIZ_PROYECTO / ".gitignore").read_text(encoding="utf-8")
        for patron in [".env", "*.key", "secrets*", ".coverage"]:
            self.assertIn(patron, gi, f"Falta patrón de seguridad en .gitignore: {patron}")

    def test_sin_secretos_hardcodeados_en_codigo(self):
        carpetas = [RAIZ_PROYECTO / "src", RAIZ_PROYECTO / "tests", RAIZ_PROYECTO / ".github"]
        for carpeta in carpetas:
            for archivo in carpeta.rglob("*"):
                if not archivo.is_file() or archivo.suffix not in {".py", ".yml", ".yaml", ".json"}:
                    continue
                if archivo.resolve() == Path(__file__).resolve():
                    continue
                contenido = archivo.read_text(encoding="utf-8", errors="ignore")
                for regex in PATRONES_SECRETOS:
                    self.assertIsNone(
                        regex.search(contenido),
                        f"Posible secreto detectado en {archivo.relative_to(RAIZ_PROYECTO)}",
                    )


if __name__ == "__main__":
    unittest.main()
