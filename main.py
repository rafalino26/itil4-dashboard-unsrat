import streamlit as st
import pandas as pd
import plotly.express as px
import os
import base64

# Mengimpor modul kamus data dari file eksternal (data.py)
from data import variabel_dict

# ================================================================
# 1. KONFIGURASI HALAMAN UTAMA (PAGE CONFIGURATION)
# ================================================================
st.set_page_config(
    page_title="Dashboard ITIL 4 UPA-TIK",
    page_icon="📊",
    layout="wide"
)

# ================================================================
# 2. INJEKSI CUSTOM CSS (THEME CUSTOMIZATION)
# ================================================================
st.markdown("""
    <style>
    /* Header Streamlit */
    [data-testid="stHeader"] {
        background-color: #dc3545;
    }

    /* Card KPI */
    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border-top: 4px solid #dc3545;
        padding: 15px 20px;
        border-radius: 6px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }

    [data-testid="stMetricValue"], [data-testid="stMetricLabel"] {
        color: #333333 !important; 
    }

    .stButton>button, .stDownloadButton>button {
        background-color: #dc3545 !important;
        color: white !important;
        border: none;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Dashboard Analisis Kematangan ITIL 4")
st.markdown("### UPA-TIK Universitas Sam Ratulangi")
st.divider()

# ================================================================
# 3. FUNGSI PEMUATAN DATA (DATA EXTRACTION & CACHING)
# ================================================================
@st.cache_data
def load_data_from_dict():
    """
    Mengekstrak dictionary dari data.py menjadi Pandas DataFrame
    untuk visualisasi dan tabel dashboard.
    """
    rows = []

    for nama_praktik, detail in variabel_dict.items():
        rows.append({
            "Nama Praktik ITIL 4": nama_praktik,
            "Mean": detail.get("mean", 0),
            "Maturity Level": detail.get("maturity_level", 0),
            "Gap Level": detail.get("gap_level", 0),
            "Status Kesenjangan": detail.get("status_kesenjangan", "Unknown"),
            "Interpretasi": detail.get("interpretasi", "-")
        })

    return pd.DataFrame(rows)

df = load_data_from_dict()

# ================================================================
# 4. SIDEBAR DAN FILTER
# ================================================================
def get_base64_image(image_path):
    """
    Encoding gambar lokal ke Base64 untuk ditampilkan dalam HTML.
    """
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

try:
    img_base64 = get_base64_image("logo_unsrat.png")

    st.sidebar.markdown(
        f"""
        <div style="text-align: center; margin-top: -40px;">
            <img src="data:image/png;base64,{img_base64}" style="width: 50px;">
            <h2 style="color: #dc3545; margin: 0; padding: 0; font-size: 22px;">ITIL 4 UNSRAT</h2>
        </div>
        """,
        unsafe_allow_html=True
    )
except FileNotFoundError:
    st.sidebar.warning("⚠️ File logo 'logo_unsrat.png' tidak ditemukan.")

st.sidebar.divider()
st.sidebar.header("⚙️ Kontrol Visualisasi")

visual_mode = st.sidebar.radio(
    "Jenis Visualisasi",
    ["Maturity Level", "Gap Level", "Skor Kematangan (Mean)"],
    index=0
)

status_filter = st.sidebar.multiselect(
    "Filter Status Kesenjangan",
    df["Status Kesenjangan"].unique(),
    default=df["Status Kesenjangan"].unique()
)

filtered_df = df[df["Status Kesenjangan"].isin(status_filter)]

# ================================================================
# 5. KPI SUMMARY
# ================================================================
col1, col2, col3, col4 = st.columns(4)

avg_mean = round(filtered_df["Mean"].mean(), 2) if not filtered_df.empty else 0
avg_level = round(filtered_df["Maturity Level"].mean(), 2) if not filtered_df.empty else 0
gap_count = (filtered_df["Gap Level"] > 0).sum() if not filtered_df.empty else 0

col1.metric("Total Praktik", len(filtered_df), help="Jumlah praktik ITIL 4 yang dianalisis.")
col2.metric("Rata-rata Skor", avg_mean, help="Rata-rata skor kuesioner pada praktik yang ditampilkan.")
col3.metric("Rata-rata Level", avg_level, help="Rata-rata tingkat kematangan aktual hasil triangulasi.")
col4.metric("Praktik Butuh Perbaikan", gap_count, help="Jumlah praktik dengan Gap Level > 0.")

st.divider()

# ================================================================
# 6. KOMPONEN ALERT
# ================================================================
def inspire_alert(title, text):
    """
    Komponen UI kustom untuk menampilkan informasi/penjelasan.
    """
    html = f"""
    <div style="background-color: #F8FAFC; border-left: 4px solid #dc3545; padding: 12px 15px; border-radius: 4px; margin-bottom: 20px;">
        <span style="color: #0F172A; font-weight: 600;">{title}</span><br>
        <span style="color: #334155; font-size: 14.5px;">{text}</span>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# ================================================================
# 7. VISUALISASI UTAMA
# ================================================================
if visual_mode == "Maturity Level":
    st.markdown("#### Tingkat Kematangan Aktual (Maturity Level)")
    inspire_alert(
        "Definisi Maturity Level",
        "Tingkat kematangan aktual merupakan hasil triangulasi antara data kuesioner, wawancara, dan bukti dokumen. Target penelitian adalah Level 4 (Managed)."
    )

elif visual_mode == "Gap Level":
    st.markdown("#### Kesenjangan Kematangan (Gap Level)")
    inspire_alert(
        "Definisi Gap Level",
        "Gap Level menunjukkan selisih antara target tingkat kematangan Level 4 (Managed) dan kondisi aktual (As-Is) tiap praktik ITIL 4."
    )

elif visual_mode == "Skor Kematangan (Mean)":
    st.markdown("#### Skor Kematangan Berdasarkan Kuesioner (Mean)")
    inspire_alert(
        "Definisi Skor Kematangan",
        "Nilai rata-rata persepsi responden yang diperoleh melalui instrumen kuesioner. Nilai ini digunakan sebagai gambaran awal, bukan sebagai maturity aktual final."
    )

custom_red_scale = [[0, "#f86170"], [1, "#dc3545"]]

if not filtered_df.empty:
    if visual_mode == "Maturity Level":
        chart = px.bar(
            filtered_df.sort_values("Maturity Level"),
            x="Maturity Level",
            y="Nama Praktik ITIL 4",
            color="Maturity Level",
            orientation="h",
            color_continuous_scale=custom_red_scale
        )
        chart.add_vline(
            x=4,
            line_dash="dash",
            line_color="#333333",
            annotation_text="Target Level 4"
        )
        chart.update_layout(
            xaxis_range=[0, 5],
            margin=dict(l=0, r=0, t=30, b=0)
        )

    elif visual_mode == "Gap Level":
        chart = px.bar(
            filtered_df.sort_values("Gap Level"),
            x="Gap Level",
            y="Nama Praktik ITIL 4",
            color="Gap Level",
            orientation="h",
            color_continuous_scale=custom_red_scale
        )
        chart.update_layout(
            xaxis_range=[0, max(1, int(filtered_df["Gap Level"].max()) + 1)],
            margin=dict(l=0, r=0, t=30, b=0)
        )

    elif visual_mode == "Skor Kematangan (Mean)":
        chart = px.bar(
            filtered_df.sort_values("Mean"),
            x="Mean",
            y="Nama Praktik ITIL 4",
            color="Mean",
            orientation="h",
            color_continuous_scale=custom_red_scale
        )
        chart.update_layout(
            xaxis_range=[0, 5],
            margin=dict(l=0, r=0, t=30, b=0)
        )

    st.plotly_chart(chart, use_container_width=True)

else:
    st.warning("Data tidak tersedia atau filter membatasi hasil pencarian.")

st.divider()

# ================================================================
# 8. PANEL ANALISIS PER PRAKTIK
# ================================================================
st.markdown("#### Analisis Mendalam & Validasi Bukti per Praktik ITIL 4")
st.write("Silakan pilih praktik spesifik untuk meninjau ringkasan analisis, akar masalah, dan bukti dokumen pendukung.")

selected_practice = st.selectbox(
    "Pemilihan Praktik ITIL 4:",
    df["Nama Praktik ITIL 4"].unique()
)

practice_data = df[df["Nama Praktik ITIL 4"] == selected_practice].iloc[0]
penjelasan = variabel_dict.get(selected_practice, {})

tooltip_level = """
Taksonomi Kematangan ITIL 4:
• 1 (Initial): Proses berjalan secara ad-hoc tanpa standarisasi.
• 2 (Repeatable): Proses berulang dengan konsistensi parsial.
• 3 (Defined): Proses telah terdokumentasi dan distandarisasi.
• 4 (Managed): Proses diukur, dipantau, dan dikendalikan berbasis metrik.
• 5 (Optimized): Proses telah dioptimalkan melalui perbaikan berkelanjutan.
"""

col_detail1, col_detail2 = st.columns(2)

with col_detail1:
    st.markdown(
        f"**Tingkat Kematangan Aktual:** Level {practice_data['Maturity Level']} ({practice_data['Interpretasi']}) ℹ️",
        help=tooltip_level
    )

with col_detail2:
    st.markdown(f"**Indeks Kesenjangan (Gap):** {practice_data['Gap Level']}")

st.divider()

st.markdown("##### Interpretasi Analitik")

def detail_box(title, content):
    """
    Rendering blok teks naratif untuk interpretasi data.
    Newline \\n akan dikonversi menjadi <br> agar tampil sebagai baris baru di HTML.
    """
    if content is None:
        content = "Data tidak tersedia."

    # Escape sederhana untuk mencegah karakter tertentu merusak HTML
    content = str(content)
    content = content.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    # Konversi newline menjadi line break HTML
    content = content.replace("\n", "<br>")

    html = f"""
    <div style="background-color: #F8F9FA; border-left: 4px solid #dc3545; padding: 12px 16px; border-radius: 4px; margin-bottom: 12px;">
        <span style="font-weight: bold; color: #1E293B;">{title}</span><br>
        <span style="color: #334155; font-size: 15px; line-height: 1.7;">{content}</span>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

detail_box("Esensi Praktik:", penjelasan.get("makna_variabel", "Data tidak tersedia."))
detail_box("Tinjauan Kondisi Aktual (As-Is):", penjelasan.get("makna_level_aktual", "Data tidak tersedia."))
detail_box("Akar Masalah Kesenjangan (Root Cause):", penjelasan.get("makna_gap_aktual", "Data tidak tersedia."))

if penjelasan.get("rekomendasi"):
    detail_box("Ringkasan Rekomendasi:", penjelasan.get("rekomendasi"))

st.markdown("---")

# ================================================================
# 9. RANGKUMAN VALIDASI BUKTI DOKUMEN
# ================================================================
st.markdown("##### 📂 Rangkuman Validasi Bukti Dokumen")

bukti_list = penjelasan.get("bukti", [])

if bukti_list:
    for b in bukti_list:
        st.markdown(f"- ✔️ {b}")
else:
    inspire_alert(
        "Status Bukti Dokumen",
        "Rangkuman bukti dokumen untuk praktik ini belum diisi pada data.py."
    )

st.write("")

# ================================================================
# 10. LAMPIRAN FILE BUKTI DOKUMEN
# ================================================================
file_bukti = penjelasan.get("file_bukti", [])

if len(file_bukti) > 0:
    st.markdown("**📂 Lampiran Bukti Dokumen Pendukung:**")

    # Format baru:
    # file_bukti = [
    #   {
    #       "label": "A1 - ...",
    #       "preview": "path/to/image.png",
    #       "dokumen": ["path/to/file.pdf"]
    #   }
    # ]

    # Fallback: kalau masih ada format lama berupa list string, tetap ditangani.
    if all(isinstance(item, str) for item in file_bukti):
        st.warning(
            "Format file_bukti masih menggunakan format lama. "
            "Disarankan memakai format baru agar preview dan dokumen dapat dikelompokkan."
        )

        max_cols = 3
        for i in range(0, len(file_bukti), max_cols):
            cols = st.columns(max_cols)
            for col_index, file_path in enumerate(file_bukti[i:i + max_cols]):
                with cols[col_index]:
                    if os.path.exists(file_path):
                        nama_file_asli = os.path.basename(file_path)
                        nama_tanpa_ext = os.path.splitext(nama_file_asli)[0]

                        if file_path.lower().endswith((".png", ".jpg", ".jpeg")):
                            st.image(
                                file_path,
                                caption=f"Bukti: {nama_tanpa_ext}",
                                use_container_width=True
                            )

                        elif file_path.lower().endswith(".pdf"):
                            with open(file_path, "rb") as pdf_file:
                                PDFbyte = pdf_file.read()

                            st.download_button(
                                label=f"📄 Unduh Dokumen: {nama_file_asli}",
                                data=PDFbyte,
                                file_name=nama_file_asli,
                                mime="application/pdf",
                                key=f"download_old_{selected_practice}_{file_path}"
                            )
                        else:
                            st.info(f"📁 Ekstensi berkas tidak terdukung: {nama_file_asli}")
                    else:
                        st.error(f"⚠️ Berkas `{file_path}` tidak ditemukan.")

    else:
        # Format baru: setiap preview punya dokumen sendiri.
        max_cols = 2

        for i in range(0, len(file_bukti), max_cols):
            cols = st.columns(max_cols)

            for col_index, bukti_item in enumerate(file_bukti[i:i + max_cols]):
                with cols[col_index]:
                    label = bukti_item.get("label", "Bukti Dokumen")
                    preview_path = bukti_item.get("preview", "")
                    dokumen_list = bukti_item.get("dokumen", [])

                    st.markdown(f"**{label}**")

                    # Preview gambar
                    if preview_path:
                        if os.path.exists(preview_path):
                            st.image(
                                preview_path,
                                caption=f"Preview: {label}",
                                use_container_width=True
                            )
                        else:
                            st.error(f"⚠️ Preview `{preview_path}` tidak ditemukan.")
                    else:
                        st.info("Preview gambar belum dicantumkan.")

                    button_key = f"show_docs_{selected_practice}_{label}"

                    if button_key not in st.session_state:
                        st.session_state[button_key] = False

                    if st.button(
                        "📂 Lihat Dokumen Pendukung"
                        if not st.session_state[button_key]
                        else "📂 Sembunyikan Dokumen Pendukung",
                        key=f"{button_key}_toggle",
                    ):
                        st.session_state[button_key] = not st.session_state[button_key]

                    # Tombol download dokumen terkait
                    if st.session_state[button_key]:

                        if dokumen_list:
                            st.markdown("#### 📄 Dokumen Pendukung")

                            for doc_path in dokumen_list:

                                if os.path.exists(doc_path):

                                    nama_file_asli = os.path.basename(doc_path)

                                    with open(doc_path, "rb") as file:
                                        file_bytes = file.read()

                                    if doc_path.lower().endswith(".pdf"):
                                        mime_type = "application/pdf"
                                    elif doc_path.lower().endswith((".png", ".jpg", ".jpeg")):
                                        mime_type = "image/png"
                                    else:
                                        mime_type = "application/octet-stream"

                                    st.download_button(
                                        label=f"📄 {nama_file_asli}",
                                        data=file_bytes,
                                        file_name=nama_file_asli,
                                        mime=mime_type,
                                        key=f"download_{selected_practice}_{label}_{nama_file_asli}",
                                        use_container_width=True,
                                    )

                                else:
                                    st.error(f"⚠️ Dokumen `{doc_path}` tidak ditemukan.")
                        else:
                            st.info("Dokumen pendukung belum dicantumkan.")

                        st.markdown("---")

else:
    inspire_alert(
        "Status Ketersediaan File",
        "File bukti dokumen untuk praktik ini belum diunggah atau belum dicantumkan pada data.py."
    )

st.divider()

# ================================================================
# 11. TABEL DATA TABULAR
# ================================================================
st.subheader("Basis Data Hasil Pengukuran (Tabular)")

st.dataframe(
    df[
        [
            "Nama Praktik ITIL 4",
            "Mean",
            "Maturity Level",
            "Gap Level",
            "Status Kesenjangan",
            "Interpretasi"
        ]
    ],
    use_container_width=True
)