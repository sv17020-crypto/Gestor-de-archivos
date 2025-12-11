from mi_modulo_ventas.gestor_archivos import GestorArchivos

# Procesar CSV
gestor_csv = GestorArchivos("ventas.csv")
df_csv = gestor_csv.procesar()
print("===== Contenido CSV =====")
print(df_csv)

# Procesar TXT
gestor_txt = GestorArchivos("datos_ejemplo.txt")
df_txt = gestor_txt.procesar()
print("\n===== Contenido TXT =====")
print(df_txt)

# Procesar JSON
gestor_json = GestorArchivos("datos_ejemplo.json")
df_json = gestor_json.procesar()
print("\n===== Contenido JSON =====")
print(df_json)
