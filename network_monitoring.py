# monitoreo_dashboard.py
import streamlit as st
import pandas as pd
import os
import time
import matplotlib.pyplot as plt
import shutil
from datetime import datetime

st.set_page_config(page_title="📡 Monitoreo de Red en Tiempo Real", layout="wide")

# Hosts a monitorear
hosts = ["8.8.8.8", "1.1.1.1", "9.9.9.9"]

# DataFrame inicial
df = pd.DataFrame(columns=["host", "estado", "timestamp"]).astype({
    "host": str,
    "estado": str,
    "timestamp": "datetime64[ns]"
})

# 📁 Crear carpeta 'data' si no existe
carpeta_data = "data"
os.makedirs(carpeta_data, exist_ok=True)

# Crear nombre único para cada sesión dentro de /data
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
nombre_archivo = os.path.join(carpeta_data, f"monitoreo_red_{timestamp}.csv")

st.title("📡 Dashboard de Monitoreo de Red en Tiempo Real")

# Contenedores dinámicos
tabla = st.empty()
grafico = st.empty()
alertas = st.empty()

contador = 0  # Controla cada cuántos ciclos se guarda el CSV

try:
    while True:
        for host in hosts:
            # Ping según el sistema operativo
            null_output = "nul" if os.name == "nt" else "/dev/null"
            respuesta = os.system(
                f"ping -n 1 {host} > {null_output}" if os.name == "nt"
                else f"ping -c 1 {host} > {null_output}"
            )
            estado = "Activo" if respuesta == 0 else "Inactivo"
            
            nuevo_registro = {
                "host": host,
                "estado": estado,
                "timestamp": pd.Timestamp.now()
            }
            df = pd.concat([df, pd.DataFrame([nuevo_registro])], ignore_index=True)

        # Mostrar tabla
        tabla.dataframe(df.tail(20), width="stretch")

        # Mostrar gráfico
        estado_counts = df.groupby(["host", "estado"]).size().unstack(fill_value=0)
        fig, ax = plt.subplots(figsize=(4, 2))
        estado_counts.plot(kind="bar", stacked=True, ax=ax)
        plt.title("Disponibilidad de Hosts")
        plt.xlabel("Host")
        plt.ylabel("Cantidad de chequeos")
        grafico.pyplot(fig)
        plt.close(fig)


        # Alertas
        ultimos = df.groupby("host").tail(1)
        mensajes_alerta = [
            f"⚠️ Host {row['host']} está CAÍDO"
            for _, row in ultimos.iterrows() if row["estado"] == "Inactivo"
        ]
        if mensajes_alerta:
            alertas.warning("\n".join(mensajes_alerta))
        else:
            alertas.success("✅ Todos los hosts activos")

        # 💾 Guardar cada 10 iteraciones (≈10 segundos)
        contador += 1
        if contador % 10 == 0:
            temp_path = f"{nombre_archivo}_temp"
            df.to_csv(temp_path, index=False)
            shutil.move(temp_path, nombre_archivo)

        time.sleep(1)

except KeyboardInterrupt:
    # Guardar al detener manualmente
    df.to_csv(nombre_archivo, index=False)
    st.warning(f"🛑 Monitoreo detenido y datos guardados en {nombre_archivo}")
