
# API de Predicción de Supervivencia - Ecocardiograma

## Descripción
API que predice la probabilidad de supervivencia de un paciente después de un ataque al corazón usando Machine Learning (Random Forest).

- Precisión del modelo: 84.6%
- Desarrollado por: Grupo Proyecto ML - SENA Ficha 3010403
- Fecha: Noviembre 2025

## URL de la API
https://tu-proyecto-ecocardiograma.onrender.com

text
*(Reemplaza con tu URL real una vez desplegada en Render)*

## Endpoints Disponibles

### 1. Información General (GET)
**URL:** `https://tu-proyecto-ecocardiograma.onrender.com/`

Abre esta URL en tu navegador para ver información del modelo, métricas y columnas requeridas.

### 2. Realizar Predicción (POST)
**URL:** `https://tu-proyecto-ecocardiograma.onrender.com/predecir`

Envía los datos del paciente y recibe la predicción de supervivencia.

## Datos Requeridos

El modelo necesita exactamente 7 valores en este orden:

1. **age_at_heart_attack** - Edad del paciente al momento del infarto
2. **pericardial_effusion** - Efusión pericárdica (0 = No, 1 = Sí)
3. **fractional_shortening** - Fracción de acortamiento (valor entre 0.0 y 1.0)
4. **epss** - Distancia E-Point Septal en milímetros
5. **lvdd** - Diámetro diastólico del ventrículo izquierdo en centímetros
6. **wall_motion_score** - Puntuación de movimiento de pared
7. **wall_motion_index** - Índice de movimiento de pared

## Cómo Usar la API

### Usando Postman
1. Abre Postman
2. Crea nueva petición POST
3. URL: `https://tu-proyecto-ecocardiograma.onrender.com/predecir`
4. Headers: `Content-Type: application/json`
5. Body → raw → JSON → Pega uno de los ejemplos de abajo
6. Click en Send

### Usando Python
import requests

url = "https://tu-proyecto-ecocardiograma.onrender.com/predecir"
datos = {"caracteristicas": [60, 0, 0.30, 8, 4.2, 12, 1.3]}

response = requests.post(url, json=datos)
resultado = response.json()

print(f"Predicción: {resultado['prediccion']}")
print(f"Probabilidad sobrevivir: {resultado['probabilidad_sobrevivir']}%")
print(f"Probabilidad no sobrevivir: {resultado['probabilidad_no_sobrevivir']}%")

text

### Usando cURL (Terminal/CMD)
curl -X POST https://tu-proyecto-ecocardiograma.onrender.com/predecir
-H "Content-Type: application/json"
-d '{"caracteristicas": [60, 0, 0.30, 8, 4.2, 12, 1.3]}'

text

## Casos de Prueba

### Caso 1: Paciente con buen pronóstico
{
"caracteristicas": [60, 0, 0.30, 8, 4.2, 12, 1.3]
}

text
**Descripción:** Paciente de 60 años, sin efusión pericárdica, valores moderados y buen fraccionamiento.

### Caso 2: Paciente de alto riesgo
{
"caracteristicas": [75, 1, 0.15, 25, 6.5, 20, 2.8]
}

text
**Descripción:** Paciente de 75 años, con efusión pericárdica, fraccionamiento bajo y valores elevados de riesgo.

## Ejemplo de Respuesta
{
"prediccion": "SOBREVIVE",
"probabilidad_sobrevivir": 79.0,
"probabilidad_no_sobrevivir": 21.0,
"datos_entrada": {
"edad_ataque": 60,
"efusion_pericardica": 0,
"fraccionamiento": 0.30,
"epss": 8,
"lvdd": 4.2,
"puntuacion_movimiento_pared": 12,
"indice_movimiento_pared": 1.3
}
}

text

## Interpretación de Resultados

- **SOBREVIVE**: El modelo predice que el paciente tiene mayor probabilidad de sobrevivir más de un año
- **NO SOBREVIVE**: El modelo predice mayor probabilidad de fallecimiento antes de un año
- Las probabilidades suman siempre 100%

## Mensajes de Error

### Error 400 - Datos incorrectos
{"error": "Se requieren exactamente 7 características"}

text
**Solución:** Verifica que envías exactamente 7 valores numéricos.

### Primera petición lenta
Render tarda 30-60 segundos en "despertar" el servidor la primera vez. Las peticiones siguientes son instantáneas.

## Métricas del Modelo

- **Accuracy:** 84.6%
- **Recall:** 57.1%
- **ROC-AUC:** 82.6%

El modelo tiene buen rendimiento general. El recall moderado indica que puede tener cierta dificultad identificando algunos casos de no supervivencia.

## Notas Importantes

- Esta API es para fines académicos y demostración
- Las predicciones son probabilísticas, no certezas
- No sustituye el criterio médico profesional
- No usar con datos reales de pacientes sin autorización

## Contacto

**Proyecto:** Machine Learning - Predicción de Supervivencia  
**Institución:** SENA - Ficha 3010403  
**Curso:** Ciencia de Datos  
**Dataset:** UCI Echocardiogram Dataset  
**Framework:** Flask  
**Despliegue:** Render

---

Gracias por usar nuestra API