import time

class ZenithX:
    def __init__(self):
        self.name = "Zenith-X"
        self.is_connected = True
        self.current_z = 0.0
        self.max_pressure = 1.0
        print(f"✅ {self.name} OS inicializado. Sistemas en línea.")

    def move_to(self, x, y, z):
        """Mueve el brazo a coordenadas espaciales."""
        # REGLA DE SEGURIDAD FÍSICA
        if z < 0:
            raise PermissionError(f"🚨 ERROR CRÍTICO: El nivel Z={z} golpearía la mesa de trabajo.")
        
        self.current_z = z
        print(f"🏗️  [MOVIMIENTO] Brazo movido a X:{x}, Y:{y}, Z:{z}")
        time.sleep(0.5) # Simulación de tiempo de motores

    def set_gripper(self, pressure):
        """Ajusta la fuerza de la pinza (0.0 a 1.0)."""
        # REGLA DE SEGURIDAD SEMÁNTICA
        if pressure > self.max_pressure:
            raise ValueError(f"🚨 SOBRECARGA: Presión de {pressure} dañaría los actuadores.")
        
        if pressure < 0:
            pressure = 0
            
        print(f"🗜️  [PINZA] Presión establecida en: {pressure * 100}%")

    def get_sensor_data(self, sensor_type):
        """Simula lecturas de sensores del entorno."""
        if sensor_type == "temperatura":
            return 24.5 # Celsius
        if sensor_type == "objeto_frágil":
            return True # Simulación de sensor de proximidad inteligente
        return None

zenith = ZenithX()