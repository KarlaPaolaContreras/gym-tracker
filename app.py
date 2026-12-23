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
        {"nombre": "Elevaciones laterales con mancuernas", "meta": "3x12-15", "descanso": "60 seg", "imagen": ""},
        {"nombre": "Curl bíceps con barra Z", "meta": "3x10-12", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Curl bíceps concentrado", "meta": "3x10-12", "descanso": "60 seg", "imagen": ""}
    ],
    "Día 3 - Glúteo, femoral, pantorrilla y abdomen": [
        {"nombre": "Hip thrust", "meta": "4x10-12", "descanso": "2-3 min", "imagen": ""},
        {"nombre": "Sentadilla sumo con mancuerna", "meta": "3x12", "descanso": "2 min", "imagen": ""},
        {"nombre": "Curl femoral sentado", "meta": "3x10-12", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Patada en polea", "meta": "3x12", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Elevación de talones en máquina", "meta": "3x12-15", "descanso": "60 seg", "imagen": ""},
        {"nombre": "Elevación de piernas (silla romana)", "meta": "3x10-12", "descanso": "60 seg", "imagen": ""},
        {"nombre": "Dead bug o bicicleta controlada", "meta": "3x16 totales", "descanso": "45 seg", "imagen": ""}
    ],
    "Día 4 - Espalda y tríceps": [
        {"nombre": "Remo con barra", "meta": "3x10-12", "descanso": "2-3 min", "imagen": ""},
        {"nombre": "Jalón al pecho agarre amplio", "meta": "3x10-12", "descanso": "2 min", "imagen": ""},
        {"nombre": "Jalón al pecho agarre neutro", "meta": "3x10-12", "descanso": "2 min", "imagen": ""},
        {"nombre": "Copa con mancuerna unilateral", "meta": "3x12", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Extensión de tríceps en polea con soga", "meta": "3x12-15", "descanso": "60 seg", "imagen": ""}
    ],
    "Día 5 (Opcional) - Pierna completa y abdomen": [
        {"nombre": "Sentadilla hack", "meta": "3x10-12", "descanso": "2-3 min", "imagen": ""},
        {"nombre": "Hip thrust", "meta": "3x10-12", "descanso": "2 min", "imagen": ""},
        {"nombre": "Curl femoral sentado", "meta": "3x10-12", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Extensión de cuádriceps", "meta": "3x12-15", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Patada en polea", "meta": "2x12", "descanso": "90 seg", "imagen": ""},
        {"nombre": "Crunch en polea alta", "meta": "3x12-15", "descanso": "60 seg", "imagen": ""},
        {"nombre": "Plancha lateral", "meta": "2x30 seg/lado", "descanso": "45 seg", "imagen": ""}
    ]
}

def cargar_rutinas():
    if os.path.exists(RUTINAS_FILE):
        with open(RUTINAS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    guardar_rutinas(RUTINAS_DEFAULT)
    return RUTINAS_DEFAULT

def guardar_rutinas(rutinas):
    with open(RUTINAS_FILE, "w", encoding="utf-8") as f:
        json.dump(rutinas, f, indent=2, ensure_ascii=False)

def cargar_historial():
    if os.path.exists(HISTORIAL_FILE):
        return pd.read_csv(HISTORIAL_FILE)
    return pd.DataFrame(columns=["Fecha", "Rutina", "Ejercicio", "Peso_kg", "Series", "Reps"])

def guardar_registro(rutina, ejercicio, peso, series, reps):
    df = cargar_historial()
    nuevo = pd.DataFrame([{
        "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Rutina": rutina,
        "Ejercicio": ejercicio,
        "Peso_kg": peso,
        "Series": series,
        "Reps": reps
    }])
    df = pd.concat([df, nuevo], ignore_index=True)
    df.to_csv(HISTORIAL_FILE, index=False)

def obtener_siguiente_rutina(rutinas, df_hist):
    nombres = list(rutinas.keys())
    if not nombres:
        return None
    if df_hist.empty:
        return nombres[0]
    ultima = df_hist.iloc[-1]["Rutina"]
    if ultima in nombres:
        idx = (nombres.index(ultima) + 1) % len(nombres)
        return nombres[idx]
    return nombres[0]

def ultimo_peso(df_hist, ejercicio):
    filtrado = df_hist[df_hist["Ejercicio"] == ejercicio]
    if not filtrado.empty:
        fila = filtrado.iloc[-1]
        return f"{fila['Peso_kg']} kg ({fila['Series']}x{fila['Reps']})"
    return "Sin registro"

def guardar_imagen(foto):
    ruta_img = os.path.join(IMG_DIR, f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{foto.name}")
    with open(ruta_img, "wb") as f:
        f.write(foto.getbuffer())
    return ruta_img

# --- INTERFAZ ---
st.title("🎀 Registro de Rutinas")

rutinas = cargar_rutinas()
df_hist = cargar_historial()
siguiente_rutina = obtener_siguiente_rutina(rutinas, df_hist)

tab1, tab2, tab3 = st.tabs(["🌸 Entrenar", "✏️ Editar Rutina", "🌿 Historial"])

# --- PESTAÑA 1: ENTRENAR ---
with tab1:
    if not rutinas:
        st.warning("No tienes rutinas creadas. Ve a la pestaña 'Editar Rutina' para agregar una.")
    else:
        if siguiente_rutina:
            st.info(f"🦋 **Te toca hoy:** {siguiente_rutina}")

        nombres_rutinas = list(rutinas.keys())
        idx_default = nombres_rutinas.index(siguiente_rutina) if siguiente_rutina in nombres_rutinas else 0
        rutina_actual = st.selectbox("Selecciona tu rutina:", nombres_rutinas, index=idx_default)
        st.caption("✨ Trabaja con RIR 2 en cada serie. Al terminar: 20-30 min de cardio moderado (caminata inclinada o bici).")

        ejercicios = rutinas[rutina_actual]

        if "completados" not in st.session_state:
            st.session_state.completados = {}

        pendientes = [
            ej["nombre"] for ej in ejercicios
            if not st.session_state.completados.get(f"{rutina_actual}_{ej['nombre']}", False)
        ]

        if not ejercicios:
            st.write("Esta rutina aún no tiene ejercicios.")
        elif pendientes:
            st.success(f"🌿 **Siguiente ejercicio:** {pendientes[0]}")
        else:
            st.balloons()
            st.success("🎉 ¡Terminaste todos los ejercicios de esta rutina!")

        st.divider()

        for i, ej in enumerate(ejercicios):
            nombre = ej["nombre"]
            meta = ej.get("meta", "")
            descanso = ej.get("descanso", "")
            clave_check = f"{rutina_actual}_{nombre}"

            titulo_exp = f"{i+1}. {nombre} | 🎯 {meta} | Último: {ultimo_peso(df_hist, nombre)}"
            with st.expander(titulo_exp, expanded=(bool(pendientes) and pendientes[0] == nombre)):
                st.caption(f"⏱️ Descanso sugerido: **{descanso}**")

                if ej.get("imagen") and os.path.exists(ej["imagen"]):
                    st.image(ej["imagen"], use_container_width=True)

                col1, col2, col3 = st.columns(3)
                peso = col1.number_input("Peso (kg)", min_value=0.0, step=2.5, key=f"peso_{clave_check}")
                series = col2.number_input("Series", min_value=1, value=3, step=1, key=f"ser_{clave_check}")
                reps = col3.number_input("Reps", min_value=1, value=12, step=1, key=f"rep_{clave_check}")

                col_btn, col_chk = st.columns([2, 1])
                if col_btn.button("Guardar registro", key=f"btn_{clave_check}"):
                    guardar_registro(rutina_actual, nombre, peso, series, reps)
                    st.session_state.completados[clave_check] = True
                    st.toast(f"✅ Guardado: {nombre} ({peso} kg)")
                    st.rerun()

                hecho = col_chk.checkbox("Listo", value=st.session_state.completados.get(clave_check, False), key=f"chk_{clave_check}")
                if hecho != st.session_state.completados.get(clave_check, False):
                    st.session_state.completados[clave_check] = hecho
                    st.rerun()

# --- PESTAÑA 2: EDITAR RUTINA ---
with tab2:
    st.subheader("Gestionar días y ejercicios")

    with st.expander("➕ Crear o eliminar un día de rutina"):
        nuevo_dia = st.text_input("Nombre del nuevo día (ej. Día 6 - Full Body):")
        if st.button("Crear día") and nuevo_dia.strip():
            if nuevo_dia.strip() not in rutinas:
                rutinas[nuevo_dia.strip()] = []
                guardar_rutinas(rutinas)
                st.success("Día creado.")
                st.rerun()
            else:
                st.warning("Ese día ya existe.")

        if rutinas:
            dia_borrar = st.selectbox("Eliminar un día completo:", list(rutinas.keys()), key="sel_borrar_dia")
            if st.button("🗑️ Eliminar este día"):
                del rutinas[dia_borrar]
                guardar_rutinas(rutinas)
                st.success("Día eliminado.")
                st.rerun()

    st.divider()

    if rutinas:
        dia_sel = st.selectbox("Elige el día que quieres modificar:", list(rutinas.keys()))
        lista_ej = rutinas[dia_sel]

        st.markdown("#### ➕ Agregar ejercicio nuevo")
        c1, c2, c3 = st.columns([2, 1, 1])
        nuevo_ej = c1.text_input("Ejercicio:", key="new_ej_name")
        nueva_meta = c2.text_input("Series x Reps:", value="3x10-12", key="new_ej_meta")
        nuevo_desc = c3.text_input("Descanso:", value="90 seg", key="new_ej_desc")
        nueva_foto = st.file_uploader("Imagen de referencia (opcional):", type=["png", "jpg", "jpeg"], key="new_ej_img")

        if st.button("Agregar ejercicio") and nuevo_ej.strip():
            ruta_img = guardar_imagen(nueva_foto) if nueva_foto else ""
            rutinas[dia_sel].append({
                "nombre": nuevo_ej.strip(),
                "meta": nueva_meta.strip(),
                "descanso": nuevo_desc.strip(),
                "imagen": ruta_img
            })
            guardar_rutinas(rutinas)
            st.success(f"Agregado '{nuevo_ej}' a {dia_sel}.")
            st.rerun()

        st.divider()

        st.markdown(f"#### ✏️ Ejercicios actuales en {dia_sel}")
        for idx, ej in enumerate(lista_ej):
            with st.expander(f"{idx+1}. {ej['nombre']} ({ej.get('meta', '')})"):
                edit_nombre = st.text_input("Nombre:", value=ej["nombre"], key=f"ed_nom_{dia_sel}_{idx}")
                ec1, ec2 = st.columns(2)
                edit_meta = ec1.text_input("Series x Reps:", value=ej.get("meta", ""), key=f"ed_meta_{dia_sel}_{idx}")
                edit_desc = ec2.text_input("Descanso:", value=ej.get("descanso", ""), key=f"ed_desc_{dia_sel}_{idx}")

                if ej.get("imagen") and os.path.exists(ej["imagen"]):
                    st.image(ej["imagen"], width=200)

                edit_foto = st.file_uploader("Cambiar o subir imagen:", type=["png", "jpg", "jpeg"], key=f"ed_img_{dia_sel}_{idx}")

                b1, b2 = st.columns(2)
                if b1.button("💾 Guardar cambios", key=f"save_{dia_sel}_{idx}"):
                    rutinas[dia_sel][idx]["nombre"] = edit_nombre.strip()
                    rutinas[dia_sel][idx]["meta"] = edit_meta.strip()
                    rutinas[dia_sel][idx]["descanso"] = edit_desc.strip()
                    if edit_foto:
                        rutinas[dia_sel][idx]["imagen"] = guardar_imagen(edit_foto)
                    guardar_rutinas(rutinas)
                    st.success("Cambios guardados.")
                    st.rerun()

                if b2.button("🗑️ Eliminar ejercicio", key=f"del_{dia_sel}_{idx}"):
                    rutinas[dia_sel].pop(idx)
                    guardar_rutinas(rutinas)
                    st.rerun()

    st.divider()
    if st.button("🔄 Restaurar rutina original del PDF"):
        guardar_rutinas(RUTINAS_DEFAULT)
        st.success("Rutina restaurada.")
        st.rerun()

# --- PESTAÑA 3: HISTORIAL ---
with tab3:
    st.subheader("Tu progreso reciente")
    if df_hist.empty:
        st.write("Aún no tienes entrenamientos registrados.")
    else:
        st.dataframe(df_hist.iloc[::-1], use_container_width=True)
        ejercicio_graf = st.selectbox("Ver progreso de peso en:", df_hist["Ejercicio"].unique())
        datos_graf = df_hist[df_hist["Ejercicio"] == ejercicio_graf].set_index("Fecha")["Peso_kg"]
        st.line_chart(datos_graf, color="#F3A6C4")
