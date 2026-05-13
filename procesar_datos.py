
import pandas as pd

# Cargar el CSV
df = pd.read_csv('datos_examen.csv')

# Cálculos solicitados
col = 'Velocidad_ms'
print(f"Media: {df[col].mean()}")
print(f"Mediana: {df[col].median()}")
print(f"Moda: {df[col].mode()[0]}")

# Frecuencias
frec_abs = df[col].value_counts().sort_index()
frec_rel = (frec_abs / len(df)) * 100
frec_cum = frec_abs.cumsum()

print("\nTabla de Frecuencias:")
tabla = pd.DataFrame({
    'Absoluta': frec_abs,
    'Relativa %': frec_rel,
    'Acumulada': frec_cum
})
print(tabla)
