# Casos de Estudio - Paradigmas de Programación

## Caso 1: Calculadora de Perímetro de Triángulo Rectángulo

**Archivo:** `caso1_triangulo.py`

### Descripción
Programa que calcula el perímetro de un triángulo rectángulo dados los dos catetos.

### Cómo ejecutar
```powershell
python caso1_triangulo.py
```

## Caso 2: Juego de Blackjack/21

**Archivos:** 
- `caso2_blackjack.py` (archivo principal)
- `juego.py` (módulo auxiliar)

### Descripción
Simulación del juego de cartas Blackjack donde el jugador compite contra la casa. El objetivo es acercarse lo más posible a 21 puntos sin pasarse.

### Cómo ejecutar
```powershell
python caso2_blackjack.py
```

### Reglas del juego
- Cada jugador comienza con 2 cartas
- El jugador decide si quiere más cartas o plantarse
- Si te pasas de 21, pierdes automáticamente
- La casa juega automáticamente (debe pedir carta si tiene menos de 17 puntos)
- Gana quien tenga más puntos sin pasarse de 21

### Valores de las cartas
- Números (2-10): valen su número
- J, Q, K: valen 10 puntos
- As: vale 11 puntos (se ajusta a 1 si es necesario para no pasarse de 21)

