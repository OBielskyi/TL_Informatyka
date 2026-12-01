# Zadanie na polimorfizm i abstrakcje
# Oleksandr Bielskyi, 2Ic

import math
from abc import ABC, abstractmethod
class Figura(ABC):
  @abstractmethod
  def pole(self) -> float:
    pass
class Kolo(Figura):
  def __init__(self, promien: float) -> None:
    self.promien = promien
  def pole(self) -> float:
    return round((math.pi * self.promien ** 2), 2)
class Kwadrat(Figura):
  def __init__(self, bok: float) -> None:
    self.bok = bok
  def pole(self) -> float:
    return round(self.bok ** 2, 2)
class Trojkat(Figura):
  def __init__(self, bok: float, wysokosc: float) -> None:
    self.bok = bok
    self.wysokosc = wysokosc
  def pole(self) -> float:
    return round(((self.bok * self.wysokosc)/2), 2)
print("KOŁO")
kolo = Kolo(float(input("Wprowadź promień (sama liczba): ")))
print(kolo.pole())
print("\nKWADRAT")
kwadrat = Kwadrat(float(input("Wprowadź długość boku (sama liczba): ")))
print(kwadrat.pole())
print("\nTROJKAT")
trojkat = Trojkat(float(input("Wprowadź długość boku: ")), float(input("Wprowadź długość wysokości (przeprowadzonej do tego boku): ")))
print(trojkat.pole())
