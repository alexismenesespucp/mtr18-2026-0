import os
import ast
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from zenith import zenith

# --- CONFIGURACIÓN INICIAL ---
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('models/gemma-3-1b-it')

def validar_codigo_ast(codigo_ia, funciones_permitidas):
    """ETAPA 3: VERIFICACIÓN (Analiza la estructura lógica)"""
    print("\n[ETAPA 3: VERIFICACIÓN ESTRUCTURAL AST]")
    try:
        arbol = ast.parse(codigo_ia)
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.Call):
                nombre_func = ""
                if isinstance(nodo.func, ast.Attribute):
                    nombre_func = nodo.func.attr
                elif isinstance(nodo.func, ast.Name):
                    nombre_func = nodo.func.id
                
                if nombre_func not in funciones_permitidas:
                    raise ValueError(f"🚫 Función no autorizada: {nombre_func}")
            
            if isinstance(nodo, (ast.While, ast.For)):
                raise ValueError("🚫 Los bucles no están permitidos en esta misión.")
        
        print("✅ Verificación exitosa: El código es seguro para los motores.")
        return True
    except Exception as e:
        print(f"🛑 BLOQUEO DE SEGURIDAD: {e}")
        return False

def ejecutar_sistema_robotico():
    print("🤖 --- INICIANDO SISTEMA ZENITH-X (WORKFLOW COMPLETO) ---")

    # ---------------------------------------------------------
    # ETAPA 1: DISEÑO (Contrato de la API y Contexto)
    # Aquí definimos las "reglas del mundo" para la IA.
    # ---------------------------------------------------------
    print("\n[ETAPA 1: DISEÑO Y CONTEXTO]")
    api_diseno = {
        "funciones": ["move_to(x, y, z)", "set_gripper(presion)", "get_sensor_data(tipo)"],
        "seguridad": "Z nunca puede ser menor a 0. Presión máxima 1.0."
    }
    
    # Obtenemos datos del mundo real (Percepción)
    temp = zenith.get_sensor_data("temperatura")
    print(f"📡 Sensores: Temperatura actual de {temp}°C detectada.")

    prompt_instrucciones = f"""
    Eres el controlador de Zenith-X. 
    API DISPONIBLE: {api_diseno['funciones']}
    REGLA: {api_diseno['seguridad']}

    MISIÓN: 
    Si la temperatura es > 40, mueve el objeto a (3, 3, 0) con presión 0.9.
    Si es menor, muévelo a (1, 1, 0.5) con presión 0.3.
    
    Responde ÚNICAMENTE con código Python usando el objeto 'zenith'.
    """

    # ---------------------------------------------------------
    # ETAPA 2: GENERACIÓN (Inferencia del Modelo)
    # ---------------------------------------------------------
    print("\n[ETAPA 2: GENERACIÓN (Gemma-3-1b-it)]")
    try:
        response = model.generate_content(prompt_instrucciones)
        codigo_ia = response.text.replace('```python', '').replace('```', '').strip()
        print(f"🧠 Código generado por la IA:\n{codigo_ia}")

        # ---------------------------------------------------------
        # ETAPA 3: VERIFICACIÓN (AST - El filtro de seguridad)
        # ---------------------------------------------------------
        if validar_codigo_ast(codigo_ia, ["move_to", "set_gripper", "get_sensor_data"]):
            
            # ---------------------------------------------------------
            # ETAPA 4: EJECUCIÓN (Acción física)
            # ---------------------------------------------------------
            print("\n[ETAPA 4: EJECUCIÓN EN HARDWARE]")
            exec(codigo_ia, {"zenith": zenith})
            print("✨ Misión cumplida sin errores.")
            
    except Exception as e:
        print(f"❌ Error crítico en el flujo: {e}")

if __name__ == "__main__":
    ejecutar_sistema_robotico()