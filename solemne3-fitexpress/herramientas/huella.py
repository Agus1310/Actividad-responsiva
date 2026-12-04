import os
import hashlib

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def huella_version():
    h = hashlib.sha256()
    for base in ("frontend", "backend"):
        for raiz, carpetas, archivos in os.walk(os.path.join(RAIZ, base)):
            carpetas[:] = sorted(c for c in carpetas if c not in ("data", "__pycache__", ".pytest_cache", "logs", ".venv"))
            for a in sorted(archivos):
                if a in (".env",) or a.endswith((".pyc", ".db")):
                    continue
                ruta = os.path.join(raiz, a)
                h.update(os.path.relpath(ruta, RAIZ).replace(os.sep, "/").encode())
                with open(ruta, "rb") as f:
                    h.update(f.read())
    return h.hexdigest()[:12]


if __name__ == "__main__":
    print(huella_version())
