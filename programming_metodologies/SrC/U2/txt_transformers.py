from utils import to_mxn, clean_str
#nesting
raw = [
    {"name": "           ana       ", "active": True,  "cash": "120.50" },
    {"name": " LUIS ", "active": False,  "cash": "0" },
    {"name": "           mara       ", "active": True,  "cash": "99.99" }
]
def clean(row: dict) -> dict:
    return {
        "name": clean_str(row["name"]),
        "active": bool(row["active"]),
        "cash_mxn": to_mxn(row["cash"])
    }

# list comprenhensions
clean_list = [clean(r) for r in raw if row["active"] == True]
print("\n\n lista original\n", raw)
print("\n\n lista formateada\n", clean_list)