import os
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai

# Configuración de ruta (un nivel arriba)
env_path = Path(__file__).resolve().parent.parent / '.env'
load_dotenv(dotenv_path=env_path)
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("🔍 Buscando modelos disponibles...")

try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ Modelo encontrado: {m.name}")
            print(f"   Soporta: {m.supported_generation_methods}\n")
except Exception as e:
    print(f"❌ Error al listar modelos: {e}")