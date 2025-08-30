# -*- coding: utf-8 -*-
# Entrenar modelo con RandomForest usando 4 síntomas y una etiqueta 'diagnostico'
# Uso: python entrenar_modelo.py --csv datos_salud_mental.csv
import argparse
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from sklearn.preprocessing import LabelEncoder
from joblib import dump

def main():
    parser = argparse.ArgumentParser(description='Entrenar modelo de salud mental (demo educativa).')
    parser.add_argument('--csv', type=str, default='datos_salud_mental.csv', help='Ruta al CSV con columnas sintoma1..4 y diagnostico')
    parser.add_argument('--seed', type=int, default=42, help='Semilla de aleatoriedad')
    args = parser.parse_args()

    df = pd.read_csv(args.csv)
    features = ['sintoma1','sintoma2','sintoma3','sintoma4']

    # Asegurar tipos numéricos
    for c in features:
        df[c] = pd.to_numeric(df[c], errors='coerce')

    # Filtrar filas válidas
    if 'diagnostico' not in df.columns:
        raise ValueError('El CSV no contiene la columna "diagnostico". Si solo tienes respuestas sin etiqueta, no se puede entrenar un modelo supervisado.')

    df = df.dropna(subset=features + ['diagnostico']).copy()
    y_raw = df['diagnostico'].astype(str).str.strip()
    X = df[features].astype(float)

    # Codificar etiquetas
    le = LabelEncoder()
    y = le.fit_transform(y_raw)

    # Dividir en train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=args.seed, stratify=y
    )

    # Modelo
    clf = RandomForestClassifier(
        n_estimators=300, max_depth=None, min_samples_split=2, random_state=args.seed,
        class_weight='balanced_subsample'
    )
    clf.fit(X_train, y_train)

    # Evaluación
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print('Precisión (accuracy):', round(acc, 4))
    print('\nReporte de Clasificación:')
    print(classification_report(y_test, y_pred, target_names=le.classes_))

    cm = confusion_matrix(y_test, y_pred)
    print('Matriz de confusión (filas=real, columnas=pred):')
    print(cm)

    # Importancia de características
    importances = clf.feature_importances_
    print('\nImportancias:')
    for name, imp in zip(features, importances):
        print(f'  {name}: {imp:.4f}')

    # Guardar artefactos
    artefacto = {
        'model': clf,
        'label_encoder': le,
        'feature_names': features
    }
    dump(artefacto, 'modelo_rf.joblib')
    print('\nModelo guardado en modelo_rf.joblib')
    # Guardar las clases por conveniencia
    pd.Series(le.classes_).to_csv('labels_clases.csv', index=False, header=['clase'])
    print('Clases guardadas en labels_clases.csv')

if __name__ == '__main__':
    main()
