"""Comprobaciones de integridad reproducibles para las tablas de partida."""
from pathlib import Path
import pandas as pd

DATOS = Path(__file__).resolve().parent / "datos"


def main():
    serie = pd.read_csv(DATOS / "serie_diaria_cuenta.csv", parse_dates=["fecha_utc"])
    metricas = pd.read_csv(DATOS / "metricas_post.csv").set_index("metrica")["valor"]
    autores = pd.read_csv(DATOS / "distribucion_aportaciones.csv")
    hilos = pd.read_csv(DATOS / "distribucion_hilos.csv")

    assert len(serie) == 90
    assert serie["fecha_utc"].is_unique and serie["fecha_utc"].is_monotonic_increasing
    assert (serie["fecha_utc"].diff().dropna() == pd.Timedelta(days=1)).all()
    assert serie.notna().all().all() and metricas.notna().all()
    for nombre in ["impresiones", "interacciones"]:
        acumulado = serie[f"{nombre}_acumuladas_cuenta"]
        assert acumulado.iloc[0] == 0
        assert acumulado.is_monotonic_increasing
        assert acumulado.iloc[-1] == metricas[f"{nombre}_cuenta_90_dias"]
    assert metricas.index.is_unique and (metricas >= 0).all()
    assert metricas["impresiones_post"] >= metricas["miembros_alcanzados_post"]
    assert metricas["porcentaje_impresiones_fuera_red"] + metricas["porcentaje_impresiones_dentro_red"] == 100
    assert (autores > 0).all().all()
    assert autores["aportaciones_por_autor"].is_unique
    assert autores["numero_de_autores"].sum() == 45
    assert (autores["aportaciones_por_autor"] * autores["numero_de_autores"]).sum() == metricas["comentarios_y_respuestas"]
    assert (hilos > 0).all().all()
    assert hilos["numero_de_hilos"].sum() == 4
    assert (hilos["respuestas_por_hilo"] * hilos["numero_de_hilos"]).sum() == 30
    print("Validación correcta: cuatro tablas, 90 días, 45 autores, 67 aportaciones.")


if __name__ == "__main__":
    main()
