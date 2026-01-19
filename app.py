import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import folium
from streamlit_folium import st_folium

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Dashboard SKP", layout="wide")

# --- BAGIAN 1: CEK JUDUL DAN STATUS SKP (PRAKTIKUM 5) ---
st.title("Cek Judul dan Status SKP")

# 1. Membaca file Excel
try:
    df = pd.read_excel("data_skp_2.xlsx")

    # 2. Membuat kolom status (default: Lulus)
    df["status"] = "Lulus"

    # 3. Membuat kolom status_judul (cek apakah judul kosong atau ada)
    df["status_judul"] = df["JUDUL"].apply(
        lambda x: "Judul Kosong" if pd.isnull(x) or x == "" else "Ada Judul"
    )

    # 4. Tampilkan dataframe di Streamlit
    st.subheader("Data SKP")
    st.dataframe(df)

    st.divider()

    # --- BAGIAN 2: PIE CHART KEILMUAN SKP (PRAKTIKUM 4) ---
    st.title("Pie Chart Keilmuan SKP")

    # Grouping data berdasarkan keilmuan
    grouped = df.groupby("keilmuan")["JUDUL"].count().reset_index()
    labels = grouped["keilmuan"]
    values = grouped["JUDUL"]

    # Plot Pie Chart
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=90)
    ax.set_title("Proporsi Judul Penelitian Berdasarkan Keilmuan")

    # Tampilkan ke Streamlit
    col1, col2 = st.columns(2)
    with col1:
        st.pyplot(fig)
    with col2:
        st.subheader("Tabel Data Per Keilmuan")
        st.dataframe(grouped)

    st.divider()

except FileNotFoundError:
    st.error("File 'data_skp_2.xlsx' tidak ditemukan. Pastikan file ada di folder yang sama.")

# --- BAGIAN 3: INTEGRASI FOLIUM (PRAKTIKUM 3) ---
st.title("Contoh Integrasi Folium + Streamlit")

# Titik tengah peta Indonesia
center_lat = -2.5489
center_lon = 118.0149

# Buat peta Folium
m = folium.Map(location=[center_lat, center_lon], zoom_start=5)

# Tampilkan di Streamlit
st_folium(m, width=700, height=500)