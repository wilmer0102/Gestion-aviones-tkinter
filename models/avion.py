from uuid import UUID, uuid4

class Avion:
    def __init__(self, aerolinea: str, modelo: str, capacidad: int, destino: str):
        self.uuid: UUID = uuid4()
        self.aerolinea = aerolinea
        self.modelo = modelo
        self.capacidad = capacidad
        self.destino = destino
        