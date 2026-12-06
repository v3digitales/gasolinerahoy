# -*- coding: utf-8 -*-
"""Descarga robusta de precios de carburantes del Ministerio y regeneración del sitio."""
import json
import os
import ssl
import subprocess
import urllib.request

API_URLS = [
    "https://energia.serviciosmin.gob.es/ServiciosRestCarburantes/PreciosCarburantes/EstacionesTerrestres/",
    "https://sedeaplicaciones.minetur.gob.es/ServiciosRESTCarburantes/PreciosCarburantes/EstacionesTerrestres/",
]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(BASE_DIR, "cache_estaciones.json")


def descargar_estaciones(cache_path: str = CACHE_PATH) -> dict:
    """Descarga el JSON oficial del Ministerio con fallback entre endpoints, curl y caché local."""
    raw = None
    for api_url in API_URLS:
        # Intento 1: urllib con cifrado compatible con sede electrónica
        try:
            ctx = ssl.create_default_context()
            ctx.set_ciphers("DEFAULT@SECLEVEL=1")
            ctx.options |= getattr(ssl, "OP_LEGACY_SERVER_CONNECT", 0x4)
            req = urllib.request.Request(
                api_url,
                headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
                candidate = resp.read().decode("utf-8")
                if candidate.strip().startswith("{"):
                    raw = candidate
                    break
        except Exception as e1:
            print(f"[API] urllib falló en {api_url} ({e1}), probando curl...")
            try:
                res = subprocess.run(
                    ["curl", "-sL", "--max-time", "35", api_url],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )
                if res.returncode == 0 and res.stdout.strip().startswith("{"):
                    raw = res.stdout
                    break
            except Exception as e2:
                print(f"[API] curl falló en {api_url} ({e2})")

    if raw:
        data = json.loads(raw)
        if data.get("ListaEESSPrecio"):
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
            print(f"[API] Descargadas {len(data['ListaEESSPrecio'])} estaciones ({data.get('Fecha', '')})")
            return data

    if os.path.exists(cache_path):
        print(f"[CACHE] Usando caché local existente: {cache_path}")
        with open(cache_path, "r", encoding="utf-8") as f:
            return json.load(f)

    raise RuntimeError("No se pudo descargar la API del Ministerio ni existe caché local.")


if __name__ == "__main__":
    datos = descargar_estaciones()
    from generar_gasolineras import generar_sitio
    generar_sitio(datos)
