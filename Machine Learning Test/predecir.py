# -*- coding: utf-8 -*-
# Cargar modelo y predecir para nuevas respuestas
# Uso: python predecir.py --csv nuevas_respuestas.csv
import argparse
import pandas as pd
import numpy as np
from joblib import load

def main():
    parser = argparse.ArgumentParser(description='Predecir diagnóstico con modelo entrenado.')
    parser.add_argument('--csv', type=str, default='nuevas_respuestas.csv', help='CSV con columnas sintoma1..4')
    args = parser.parse_args()

    artefacto = load('modelo_rf.joblib')
    model = artefacto['model']
    le = artefacto['label_encoder']
    features = artefacto['feature_names']

    df = pd.read_csv(args.csv)
    for c in features:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    X = df[features].astype(float)

    pred = model.predict(X)
    proba = model.predict_proba(X)
    etiquetas = le.inverse_transform(pred)

    # Construir salida
    out = df.copy()
    out['prediccion'] = etiquetas
    # prob. de la clase predicha
    out['confianza'] = proba.max(axis=1).round(4)

    out.to_csv('predicciones.csv', index=False)
    print('Predicciones guardadas en predicciones.csv')
    print(out.head())

if __name__ == '__main__':
    main()
