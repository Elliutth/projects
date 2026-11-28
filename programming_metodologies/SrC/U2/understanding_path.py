from pathlib import Path

# base va a representar la ruta de mi proyecto
BASE = Path(__file__).resolve().parent.parent
print(BASE)

RAW =   BASE / "data" / "raw"
CLEAN = BASE / "data" / "clean"
print(RAW)
print(CLEAN)