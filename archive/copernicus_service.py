import copernicusmarine
import pandas as pd
import os
from pathlib import Path
from datetime import datetime

# --- CONFIGURATION ---
USERNAME = os.environ.get("COPERNICUSMARINE_SERVICE_USERNAME")
PASSWORD = os.environ.get("COPERNICUSMARINE_SERVICE_PASSWORD")

# Date pivot pour basculer entre Archives (Reanalysis) et Temps Réel
DATE_PIVOT = datetime(2022, 1, 1)

# MAPPING OFFICIEL (METOFFICE pour SST)
PRODUCT_MAPPING = {
    'SST': { 
        'nrt_id': 'METOFFICE-GLO-SST-L4-NRT-OBS-SST-V2',
        'my_id':  'METOFFICE-GLO-SST-L4-REP-OBS-SST',
        'variable': 'analysed_sst' 
    },
    'SSS': { 
        'nrt_id': 'cmems_mod_glo_phy_anfc_0.083deg_P1D-m',
        'my_id':  'cmems_mod_glo_phy_my_0.083deg_P1D-m',
        'variable': 'so' 
    },
    'Chl-a': { 
        'nrt_id': 'cmems_mod_glo_bgc_anfc_0.25deg_P1D-m', 
        'my_id':  'cmems_mod_glo_bgc_my_0.25deg_P1D-m', 
        'variable': 'chl' 
    },
    # Alias
    'Température (SST)': { 'nrt_id': 'METOFFICE-GLO-SST-L4-NRT-OBS-SST-V2', 'my_id': 'METOFFICE-GLO-SST-L4-REP-OBS-SST', 'variable': 'analysed_sst' },
    'Salinité (SSS)': { 'nrt_id': 'cmems_mod_glo_phy_anfc_0.083deg_P1D-m', 'my_id': 'cmems_mod_glo_phy_my_0.083deg_P1D-m', 'variable': 'so' },
    'Chlorophylle (Chl-a)': { 'nrt_id': 'cmems_mod_glo_bgc_anfc_0.25deg_P1D-m', 'my_id': 'cmems_mod_glo_bgc_my_0.25deg_P1D-m', 'variable': 'chl' }
}

def get_dynamic_data(indicator, start_date_str, end_date_str, zone_bbox):
    print(f" COPERNICUS : Tentative de connexion pour {indicator} ({start_date_str})...")
    
    key = indicator
    if "SST" in indicator: key = 'SST'
    elif "SSS" in indicator: key = 'SSS'
    elif "Chl" in indicator: key = 'Chl-a'

    cfg = PRODUCT_MAPPING.get(key)
    if not cfg:
        print(f" ERREUR: Indicateur inconnu '{indicator}'")
        return []

    try:
        # --- FIX CRITIQUE : SUPPRESSION FICHIER BLOQUANT ---
        # On supprime le fichier de credentials s'il existe pour éviter la question [y/N]
        cred_path = Path.home() / ".copernicusmarine" / ".copernicusmarine-credentials"
        if cred_path.exists():
            try:
                os.remove(cred_path)
                print("🧹 Ancien fichier d'identification supprimé (éviter blocage).")
            except Exception as del_err:
                print(f" Impossible de supprimer les credentials : {del_err}")
        # ---------------------------------------------------

        # 1. AUTHENTIFICATION
        copernicusmarine.login(
            username=USERNAME, 
            password=PASSWORD
        )

        # 2. Choix du dataset
        start_date_obj = datetime.strptime(start_date_str, "%Y-%m-%d")
        selected_id = cfg['my_id'] if start_date_obj < DATE_PIVOT else cfg['nrt_id']
        
        print(f"   -> Dataset ciblé : {selected_id}")

        # 3. Récupération
        ds = copernicusmarine.open_dataset(
            dataset_id=selected_id,
            minimum_longitude=zone_bbox[0],
            maximum_longitude=zone_bbox[2],
            minimum_latitude=zone_bbox[1],
            maximum_latitude=zone_bbox[3],
            start_datetime=f"{start_date_str}T00:00:00",
            end_datetime=f"{end_date_str}T23:59:59"
        )

        # 4. Conversion
        data_array = ds[cfg['variable']]
        
        if 'depth' in data_array.coords:
            data_array = data_array.isel(depth=0)

        df = data_array.to_dataframe().reset_index().dropna()

        print(f"   -> Données brutes reçues : {len(df)} lignes")

        if len(df) > 5000:
            df = df.sample(5000)

        df = df.rename(columns={
            'latitude': 'lat',
            'longitude': 'lon',
            cfg['variable']: 'valeur'
        })

        return df[['lat', 'lon', 'valeur']].to_dict(orient='records')

    except Exception as e:
        print(f" ERREUR COPERNICUS : {e}")
        return []