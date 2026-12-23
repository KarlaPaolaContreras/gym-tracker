import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(page_title="Mi Gym Tracker", page_icon="🎀", layout="centered")

# --- ESTILOS PASTEL (ROSA, AZUL Y VERDE) ---
st.html("""
<style>
    .stApp {
        background: linear-gradient(135deg, #FFF5F8 0%, #F0F9FF 50%, #F2FBF5 100%);
        color: #4A4458;
    }
    h1, h2, h3, h4 {
        color: #7A5470 !important;
        font-weight: 700 !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(255, 255, 255, 0.75);
        padding: 6px;
        border-radius: 16px;
        border: 1px solid #F7D1E0;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px;
        color: #6B5B7B;
        font-weight: 600;
        padding: 8px 16px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FADADD !important;
        color: #5C3D54 !important;
    }
    .stButton > button {
        background-color: #F9C6D9 !important;
        color: #4A3544 !important;
        border: 1.5px solid #F3A6C4 !important;
        border-radius: 14px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease-in-out;
    }
    .stButton > button:hover {
        background-color: #C7E8FA !important;
        border-color: #93D1F2 !important;
        color: #2E4C5E !important;
        transform: translateY(-1px);
    }
    div[data-testid="stExpander"] {
        background-color: rgba(255, 255, 255, 0.88) !important;
        border: 1.5px solid #D6ECFA !important;
        border-radius: 16px !important;
        box-shadow: 0 4px 10px rgba(244, 194, 215, 0.18);
        margin-bottom: 10px;
    }
    div[data-testid="stAlert"][data-baseweb="notification"] {
        border-radius: 14px !important;
    }
    .stAlert:has([data-testid="stAlertContentInfo"]) {
        background-color: #E3F4FE !important;
        border: 1.5px solid #A7DBF8 !important;
        color: #2C5269 !important;
    }
    .stAlert:has([data-testid="stAlertContentSuccess"]) {
        background-color: #E2F8EC !important;
        border: 1.5px solid #A4E5C0 !important;
        color: #27593D !important;
    }
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
        border: 1.5px solid #F5CEE0 !important;
    }
    hr {
        border-color: #F3D5E4 !important;
    }
</style>
""")

# Carpeta local para Streamlit Cloud
BASE_DIR = "GymTracker"
IMG_DIR = os.path.join(BASE_DIR, "imagenes")
RUTINAS_FILE = os.path.join(BASE_DIR, "rutinas.json")
HISTORIAL_FILE = os.path.join(BASE_DIR, "historial_gym.csv")

os.makedirs(IMG_DIR, exist_ok=True)

# Tu rutina precargada
RUTINAS_DEFAULT = {
    "Día 1 - Cuádriceps, pantorrilla y abdomen": [
        {"nombre": "Sentadilla hack", "meta": "4x10-12", "descanso": "2-3 min", "imagen": ""},
        {"nombre": "Prensa", "meta": "4x12", "descanso": "2-3 min", "imagen": ""},
        {"nombre": "Extensión de cuádriceps", "meta": "3x12-15", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Costurera (pantorrilla)", "meta": "3x15", "descanso": "60 seg", "imagen": ""},
        {"nombre": "Crunch en polea alta", "meta": "3x12-15", "descanso": "60 seg", "imagen": ""},
        {"nombre": "Plancha frontal", "meta": "3x30-45 seg", "descanso": "45 seg", "imagen": ""}
    ],
    "Día 2 - Pecho, hombro y bíceps": [
        {"nombre": "Press de pecho en máquina", "meta": "3x10-12", "descanso": "2 min", "imagen": ""},
        {"nombre": "Press militar en máquina", "meta": "3x10-12", "descanso": "2 min", "imagen": ""},
        
