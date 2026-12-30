"""Reproduce el modelo de gasto adicional con el Excel del ejercicio."""

import argparse
from pathlib import Path

import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor

CATEGORIAS_A_LIMPIAR = [
    "Hotel", "Canal_Distribucion", "Segmento_Cliente",
    "Tipo_Habitacion", "Regimen_Alimenticio", "Tipo_Deposito",
]
VARIABLES = [
    "Hotel", "Mes_CheckIn", "Dia_Semana_CheckIn",
    "Canal_Distribucion", "Segmento_Cliente", "Tipo_Habitacion",
    "Regimen_Alimenticio", "Lead_Time_Dias", "Noches_Estancia",
    "Adultos", "Ninos", "Tipo_Deposito", "Cliente_Fidelizado",
    "Reservas_Previas", "Cancelaciones_Previas",
]
OBJETIVO = "Gasto_Ancillary_EUR"


def main(excel):
    reservas = pd.read_excel(excel, sheet_name="Datos_Reservas")
    datos = reservas.drop_duplicates().copy()

    for columna in CATEGORIAS_A_LIMPIAR:
        datos[columna] = (
            datos[columna].astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
            .str.lower()
            .replace("", pd.NA)
        )
    datos["Regimen_Alimenticio"] = datos["Regimen_Alimenticio"].replace(
        {"ad": "alojamiento y desayuno (ad)"}
    )

    estancias = datos.loc[datos["Fue_Cancelada"].eq(0) & datos[OBJETIVO].notna()].copy()
    estancias["Lead_Time_Dias"] = estancias["Lead_Time_Dias"].where(
        estancias["Lead_Time_Dias"].ge(0)
    )

    X_train, X_test, y_train, y_test = train_test_split(
        estancias[VARIABLES], estancias[OBJETIVO], test_size=0.20, random_state=42
    )
    X_train = X_train.copy()
    X_test = X_test.copy()
    numericas = X_train.select_dtypes(include="number").columns
    categorias = X_train.columns.difference(numericas)
    medianas = X_train[numericas].median()

    for conjunto in (X_train, X_test):
        conjunto[numericas] = conjunto[numericas].fillna(medianas)
        conjunto[categorias] = conjunto[categorias].fillna("sin dato")

    X_train = pd.get_dummies(X_train, columns=categorias, dtype=int)
    X_test = pd.get_dummies(X_test, columns=categorias, dtype=int)
    X_test = X_test.reindex(columns=X_train.columns, fill_value=0)

    modelo = XGBRegressor(
        objective="reg:squarederror",
        n_estimators=200,
        max_depth=3,
        learning_rate=0.05,
        random_state=42,
    )
    modelo.fit(X_train, y_train)
    gasto_estimado = modelo.predict(X_test).clip(min=0)
    mediana_estimada = [y_train.median()] * len(y_test)

    print(f"Entrenamiento: {len(X_train)} reservas | Prueba: {len(X_test)} reservas")
    print(f"MAE mediana: {mean_absolute_error(y_test, mediana_estimada):.2f} EUR")
    print(f"MAE XGBoost: {mean_absolute_error(y_test, gasto_estimado):.2f} EUR")
    print(f"RMSE: {mean_squared_error(y_test, gasto_estimado) ** 0.5:.2f} EUR")
    print(f"R²: {r2_score(y_test, gasto_estimado):.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("excel", type=Path, help="Excel con la hoja Datos_Reservas")
    main(parser.parse_args().excel)
