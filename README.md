# Network-Monitoring-System

# 📡 Monitoreo de Red en Tiempo Real

Este proyecto implementa un dashboard interactivo en Streamlit para monitorear el estado de conexión de distintos hosts (por ejemplo, direcciones IP o dominios).  
El sistema realiza pings periódicos, actualiza métricas visuales en tiempo real y genera un archivo `.csv` histórico por cada sesión ejecutada.

---

## 🚀 Características principales

- ✅ **Monitoreo en vivo** de varios hosts simultáneamente  
- 📊 **Visualización gráfica** del estado (Activo/Inactivo)  
- ⚠️ **Alertas dinámicas** cuando un host se cae  
- 💾 **Generación automática de CSV** único por cada ejecución  
- 🕒 **Actualización continua** sin reiniciar el dashboard  

---
## 🧠 Funcionamiento

El sistema realiza un ping cada segundo a los hosts definidos en la lista hosts.

Los resultados se almacenan en un DataFrame de pandas y se actualizan en pantalla en tiempo real.

Cada 10 segundos se guarda automáticamente un nuevo estado en el CSV temporal.

Al detener la ejecución (Ctrl+C o cerrar Streamlit), se guarda el archivo final en formato

<img width="1537" height="818" alt="image" src="https://github.com/user-attachments/assets/8de5142e-1e49-4ce4-9427-a0b340085206" />
