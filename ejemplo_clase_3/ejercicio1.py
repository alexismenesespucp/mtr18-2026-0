import os
import time
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from zenith import zenith  # Importamos la instancia real del robot

# 1. CARGA DE CONFIGURACIÓN SEGURA
# Buscamos el .env un nivel arriba de este script
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("🚨 Error: No se encontró GEMINI_API_KEY en el .env")

genai.configure(api_key=api_key)
# Usamos el modelo que verificamos disponible en tu nivel gratuito
model = genai.GenerativeModel('models/gemma-3-1b-it')

# 2. MEMORIA SEMÁNTICA (El mapa del mundo que permite el alto nivel)
MAPA_DEL_ALMACEN = """
OBJETOS EN ESCENA:
- vaso_cristal: Ubicado en (0.2, 0.5, 0.1). Propiedad: Frágil.
- caja_repuestos: Ubicada en (1.5, -0.5, 0.0). Propiedad: Pesado.

UBICACIONES DE DESTINO:
- mesa_laboratorio: Coordenadas (1.0, 2.0, 0.5)
- estante_seguridad: Coordenadas (0.0, 3.0, 1.2)
"""

def orquestador_zenith(instruccion_usuario):
    print(f"\n👤 Sofia dice: '{instruccion_usuario}'")
    
    # SYSTEM PROMPT: Definimos el razonamiento lógico
    prompt_sistema = f"""
    Eres el Sistema Operativo de Alto Nivel de Zenith-X.
    Tu misión es traducir lenguaje natural a comandos técnicos de Python.
    
    ESTE ES EL MAPA DEL MUNDO ACTUAL:
    {MAPA_DEL_ALMACEN}
    
    API DISPONIBLE:
    - zenith.move_to(x, y, z)
    - zenith.set_gripper(pressure) # Rango 0.0 a 1.0
    
    REGLAS DE SEGURIDAD Y LÓGICA:
    1. Si un objeto es 'Frágil', usa presión de pinza 0.2.
    2. Si un objeto es 'Pesado', usa presión de pinza 0.9.
    3. Para mover un objeto, primero ve a su ubicación, cierra la pinza, y luego ve al destino.
    4. Prohibido Z negativo.
    
    Responde ÚNICAMENTE con el código Python necesario.
    """

    try:
        # FASE DE RAZONAMIENTO (Gemini consulta el mapa y genera la ruta)
        print("🤔 Zenith-X está pensando...")
        respuesta = model.generate_content(f"{prompt_sistema}\nTarea: {instruccion_usuario}")
        codigo_generado = respuesta.text.replace('```python', '').replace('```', '').strip()
        
        print(f"🤖 Lógica generada:\n{codigo_generado}\n")

        # FASE DE SEGURIDAD (Filtro de ejecución)
        contexto_ejecucion = {"zenith": zenith}
        
        # Ejecución en Sandbox
        exec(codigo_generado, {"__builtins__": {}}, contexto_ejecucion)
        print("✅ Tarea ejecutada con éxito.")

    except Exception as e:
        if "429" in str(e):
            print("⏳ Error de cuota: El cerebro está saturado. Espera 60 segundos.")
        else:
            print(f"🚨 Fallo en la misión: {e}")

# --- LABORATORIO PRÁCTICO ---
if __name__ == "__main__":
    # Ahora Sofia puede dar órdenes sin saber las coordenadas
    orquestador_zenith("Lleva el vaso de cristal a la mesa del laboratorio")
    
    # Opcional: Probar el objeto pesado
    # time.sleep(2) # Pausa para evitar error 429
    # orquestador_zenith("Mueve la caja de repuestos al estante de seguridad")