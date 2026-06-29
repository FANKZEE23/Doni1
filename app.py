import streamlit as st
import pandas as pd
import plotly.express as px

# Konfigurasi Halaman (Harus diletakkan paling atas)
st.set_page_config(page_title="Dashboard Rasio Tempat Tidur RS", page_icon="🏥", layout="wide")

# Judul Dashboard
st.title("🏥 Dashboard Rasio Tempat Tidur RS Kelas C & D per Populasi")
st.markdown("Visualisasi data rasio tempat tidur rumah sakit (Kelas C dan D) terhadap jumlah penduduk di berbagai provinsi di Indonesia.")
st.markdown("---")

# Fungsi untuk memuat data (menggunakan cache agar lebih cepat)
@st.cache_data
def load_data():
    # Pastikan nama file sesuai dengan file CSV Anda
    file_name = "Rasio Bed To Population Rumah Sakit Kelas C dan D tiap Provinsi Di Indonesia.csv"
    try:
        df = pd.read_csv(file_name)
        return df
    except FileNotFoundError:
        st.error(f"⚠️ File CSV '{file_name}' tidak ditemukan. Pastikan file berada di folder yang sama dengan app.py.")
        st.stop()

# Memuat data
df = load_data()

# ================= SIDEBAR =================
st.sidebar.header("⚙️ Pengaturan Grafik")
st.sidebar.write("Sesuaikan tampilan data di bawah ini:")

# Pilihan untuk mengurutkan grafik (Sorting)
sort_by = st.sidebar.selectbox(
    "Urutkan Grafik Berdasarkan:", 
    ["Rasio", "Total Tempat Tidur", "Jumlah Penduduk"]
)
sort_ascending = st.sidebar.checkbox("Urutan dari Terkecil (Ascending)", value=False)

# Mengurutkan dataframe berdasarkan pilihan di sidebar
df_sorted = df.sort_values(by=sort_by, ascending=sort_ascending)

# ================= METRIK UTAMA =================
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total Provinsi", value=len(df))
with col2:
    st.metric(label="Total Tempat Tidur Nasional", value=f"{df['Total Tempat Tidur'].sum():,.0f}")
with col3:
    st.metric(label="Rata-rata Rasio Nasional", value=f"{df['Rasio'].mean():.2f}")

st.write("") # Spasi kosong

# ================= TABS KONTEN =================
tab1, tab2, tab3 = st.tabs(["📊 Bar Chart", "🗄️ Tabel Data", "📈 Analisis Sebaran"])

with tab1:
    st.subheader(f"Distribusi {sort_by} Tiap Provinsi")
    # Membuat Bar Chart Interaktif menggunakan Plotly
    fig_bar = px.bar(
        df_sorted, 
        x="Provinsi", 
        y=sort_by,
        color=sort_by, 
        color_continuous_scale="Viridis",
        text_auto='.2s'
    )
    fig_bar.update_layout(xaxis_tickangle=-45, height=600)
    st.plotly_chart(fig_bar, use_container_width=True)

with tab2:
    st.subheader("Data Lengkap Provinsi")
    # Menampilkan DataFrame dengan format angka yang rapi
    st.dataframe(
        df.style.format({
            "Total Tempat Tidur": "{:,.0f}", 
            "Jumlah Penduduk": "{:,.1f}", 
            "Rasio": "{:.4f}"
        }), 
        use_container_width=True,
        height=500
    )

with tab3:
    st.subheader("Korelasi Populasi vs Total Tempat Tidur")
    st.markdown("Ukuran *bubble* pada grafik ini menunjukkan nilai **Rasio** masing-masing provinsi.")
    # Membuat Scatter Plot / Bubble Chart menggunakan Plotly
    fig_scatter = px.scatter(
        df, 
        x="Jumlah Penduduk", 
        y="Total Tempat Tidur",
        size="Rasio", 
        color="Provinsi", 
        hover_name="Provinsi",
        size_max=30
    )
    fig_scatter.update_layout(height=600)
    st.plotly_chart(fig_scatter, use_container_width=True)