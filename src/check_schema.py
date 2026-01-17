from load_data import load_cve
from load_data import load_persona

cve_ds = load_cve()

print("Jumlah data:", len(cve_ds))
print("\nNama field (schema):")
print(cve_ds.column_names)

persona_ds = load_persona()

print("Schema persona:")
print(persona_ds.column_names)

print("\nSample raw persona row:")
print(persona_ds[0])

