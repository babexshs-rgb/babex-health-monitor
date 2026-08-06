# BABEX Health Monitor

## Objetivo

Desarrollar un sistema profesional de monitorización y diagnóstico para Home Assistant.

El proyecto debe ser capaz de evaluar automáticamente la salud del sistema, detectar problemas, proponer soluciones y ofrecer un informe claro tanto para usuarios domésticos como avanzados.

---

# Principios del proyecto

- Código sencillo.
- Una responsabilidad por clase.
- Arquitectura modular.
- Fácil de ampliar.
- Compatible con Home Assistant.
- Preparado para funcionar también fuera de Home Assistant.

---

# Arquitectura

main.py
↓
Engine
↓
Checks
↓
CheckResult
↓
Report

---

# Versiones

## v0.1

- CPU
- Memoria
- Disco
- Health Score

## v0.2

- Temperatura
- Swap
- Load Average
- Uptime

## v0.3

- SQLite
- Base de datos
- Rendimiento

## v0.4

- Integraciones
- Entidades
- Automatizaciones
- Scripts

## v1.0

Sistema inteligente de diagnóstico con recomendaciones automáticas.

---

# Reglas de desarrollo

1. Nunca duplicar código.
2. Nunca mezclar responsabilidades.
3. Cada Check devuelve un CheckResult.
4. Engine nunca conoce la lógica de los Checks.
5. Los Checks nunca conocen a Engine.
6. Todo cambio debe mejorar la mantenibilidad.

---

# Estado actual

Infraestructura:
✔ Completada

Arquitectura:
✔ Completada

Checks básicos:
En desarrollo