from flask import Flask, request, jsonify
import joblib
import numpy as np
import json

app = Flask(__name__)

# Cargar modelo y scaler
modelo = joblib.load('models/modelo_random_forest.pkl')
scaler = joblib.load('models/scaler.pkl')

@app.route('/')
def home():
    # Cargar información del modelo
    with open('model_info.json', 'r', encoding='utf-8') as f:
        info = json.load(f)
    
    return jsonify({
        "mensaje": "API de Predicción de Supervivencia - Ecocardiograma",
        "modelo": info["modelo"],
        "autor": info["autor"],
        "fecha": info["fecha"],
        "metricas": info["metricas_test"],
        "columnas_requeridas": info["columnas_requeridas"],
        "descripcion_target": info["descripcion_target"],
        "endpoints": {
            "/": "Información general",
            "/predecir": "POST - Realizar predicción"
        }
    })

@app.route('/predecir', methods=['POST'])
def predecir():
    try:
        data = request.get_json()
        
        # Espera un array con 7 valores en este orden:
        # [age_at_heart_attack, pericardial_effusion, fractional_shortening, 
        #  epss, lvdd, wall_motion_score, wall_motion_index]
        caracteristicas = data['caracteristicas']
        
        if len(caracteristicas) != 7:
            return jsonify({"error": "Se requieren exactamente 7 características"}), 400
        
        # Escalar y predecir
        X = np.array(caracteristicas).reshape(1, -1)
        X_scaled = scaler.transform(X)
        prediccion = modelo.predict(X_scaled)[0]
        probabilidades = modelo.predict_proba(X_scaled)[0]
        
        resultado = "SOBREVIVE" if prediccion == 1 else "NO SOBREVIVE"
        
        return jsonify({
            "prediccion": resultado,
            "probabilidad_sobrevivir": round(float(probabilidades[1]) * 100, 2),
            "probabilidad_no_sobrevivir": round(float(probabilidades[0]) * 100, 2),
            "datos_entrada": {
                "edad_ataque": caracteristicas[0],
                "efusion_pericardica": caracteristicas[1],
                "fraccionamiento": caracteristicas[2],
                "epss": caracteristicas[3],
                "lvdd": caracteristicas[4],
                "puntuacion_movimiento_pared": caracteristicas[5],
                "indice_movimiento_pared": caracteristicas[6]
            }
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
