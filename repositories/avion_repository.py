from typing import List
from uuid import UUID
from models.avion import Avion

class AvionRepository:
    def __init__(self) -> None:
        self._aviones: List[Avion] = [
            Avion("Aeronet", "Boeing 737", 180, "Santo Domingo"),
            Avion("American Airlines", "Airbus A320", 150, "Miami"),
            Avion("Copa Airlines", "Boeing 737", 160, "Panama")
        ]

    def find_all(self) -> List[Avion]:
        return self._aviones

    def create_one(self, avion: Avion) -> None:
        self._aviones.append(avion)

    def delete_one(self, uuid: UUID) -> None:
        self._aviones = [a for a in self._aviones if a.uuid != uuid]

    def update_one(self, uuid: UUID, aerolinea: str, modelo: str, capacidad: int, destino: str) -> None:
        for avion in self._aviones:
            if avion.uuid == uuid:
                avion.aerolinea = aerolinea
                avion.modelo = modelo
                avion.capacidad = capacidad
                avion.destino = destino
                break
            