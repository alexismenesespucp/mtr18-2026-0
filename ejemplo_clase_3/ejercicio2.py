import os
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from zenith import zenith # Importamos nuestra clase ZenithX

# 1. SETUP INICIAL
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('models/gemma-3-1b-it')

def mision_caja_misteriosa():
    print("🕵️ Zenith-X iniciando protocolo de inspección...")
    
    # PASO 1: PERCEPCIÓN (Obtenemos datos reales de los sensores del robot)
    temp = zenith.get_sensor_data("temperatura")
    es_fragil = zenith.get_sensor_data("objeto_frágil")
    
    print(f"📡 Datos de sensores: Temp={temp}°C, ¿Es frágil?={es_fragil}")

    # PASO 2: RAZONAMIENTO (Gemini decide el destino según los sensores)
    prompt_mision = f"""
    Eres el experto en seguridad de Zenith-X. Has detectado un objeto desconocido.
    
    DATOS ACTUALES DEL SENSOR:
    - Temperatura detectada: {temp}°C
    - Sensor de fragilidad: {'SÍ' if es_fragil else 'NO'}
    
    REGLAS DE CLASIFICACIÓN:
    1. Si la temperatura es > 40°C, es 'Peligroso'. Destino: (3.0, 3.0, 0.0) - Zona de Desecho.
    2. Si es frágil y temperatura normal, es 'Médico'. Destino: (0.0, 3.0, 1.2) - Estante Seguridad.
    3. En cualquier otro caso, es 'Carga General'. Destino: (1.0, 2.0, 0.5) - Mesa Laboratorio.

    Genera el código Python para:
    1. Ajustar la pinza (0.2 si es frágil, 0.6 si no).
    2. Mover el objeto desde su origen (0.5, 0.5, 0.1) al destino correcto.
    
    Responde solo con código.
    """

    try:
        respuesta = model.generate_content(prompt_mision)
        codigo_ia = respuesta.text.replace('```python', '').replace('```', '').strip()
        
        print(f"🤖 Decisión de la IA:\n{codigo_ia}\n")
        
        # PASO 3: ACCIÓN (Ejecución controlada)
        exec(codigo_ia, {"zenith": zenith})
        print("✅ Misión de inspección finalizada.")

    except Exception as e:
        print(f"🚨 Error en la exploración: {e}")

# --- INICIAR EJERCICIO ---
if __name__ == "__main__":
    mision_caja_misteriosa()