import streamlit as st
import urllib.parse

# 1. SAYFA AYARLARI
RADAR_ICON = "https://cdn-icons-png.flaticon.com/512/2504/2504822.png?v=5"
st.set_page_config(page_title="RadarX | Alışveriş & Araç", page_icon=RADAR_ICON, layout="wide")

# 2. MODERN CSS (MOBİL ODAKLI)
st.markdown(f"""
    <style>
    #MainMenu, footer, header {{visibility: hidden;}}
    .stApp {{background: radial-gradient(circle at center, #1a1a2e 0%, #0d0d15 100%);}}
    h1, h2, h3, p, span, div, label, b, .stMarkdown {{ color: #FFFFFF !important; }}

    .glass-card {{
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 15px;
        padding: 12px;
        margin-bottom: 10px;
        text-align: center;
    }}
    .advantage-badge {{
        background: rgba(56, 189, 248, 0.2);
        color: #38BDF8 !important;
        padding: 2px 8px;
        border-radius: 5px;
        font-size: 11px;
    }}
    /* Rehber Kutusu Stili */
    .guide-box {{
        background: rgba(255, 255, 255, 0.02);
        border: 1px dashed rgba(255, 255, 255, 0.2);
        padding: 15px;
        border-radius: 10px;
        margin-top: 20px;
    }}
    </style>
    """, unsafe_allow_html=True)

# 3. LOGO
st.markdown("<h1 style='text-align: center; margin-bottom: 0;'>🎯 RADAR<span style='color:#38BDF8'>X</span></h1>",
            unsafe_allow_html=True)
st.markdown("<p style='text-align: center; opacity: 0.6; font-size: 14px;'>Emlak, Vasıta ve Alışveriş Radarı</p>",
            unsafe_allow_html=True)

# 4. ARAMA MOTORU
col_l, col_m, col_r = st.columns([0.05, 0.9, 0.05])
with col_m:
    search_query = st.text_input("", placeholder="Ürün, marka veya model yazın...", label_visibility="collapsed")

    # Hızlı Kısayollar (Mobilde Çok Pratik)
    st.write("")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        if st.button("iPhone 15"): search_query = "iPhone 15"
    with c2:
        if st.button("Honda Civic"): search_query = "Honda Civic"
    with c3:
        if st.button("PS5"): search_query = "PS5"
    with c4:
        if st.button("Dyson V15"): search_query = "Dyson V15"

st.divider()

if search_query:
    encoded_query = urllib.parse.quote(search_query)

    # 5. MAĞAZA LİSTESİ (SAHİBİNDEN & ARABAM.COM DAHİL)
    stores = [
        {"Mağaza": "Sahibinden", "Puan": "🏠 Vasıta & Emlak", "Avantaj": "İkinci El Dev Arşiv",
         "Link": f"https://www.sahibinden.com/arama?query={encoded_query}"},
        {"Mağaza": "Arabam.com", "Puan": "🚗 Sadece Araç", "Avantaj": "Ekspertizli İlanlar",
         "Link": f"https://www.arabam.com/ikinci-el?searchText={encoded_query}"},
        {"Mağaza": "Amazon TR", "Puan": "📦 Sıfır Ürün", "Avantaj": "Prime Kargo & İade",
         "Link": f"https://www.amazon.com.tr/s?k={encoded_query}"},
        {"Mağaza": "Trendyol", "Puan": "🛍️ Popüler", "Avantaj": "Bol Yorum & Kupon",
         "Link": f"https://www.trendyol.com/sr?q={encoded_query}"},
        {"Mağaza": "Hepsiburada", "Puan": "🛡️ Güvenilir", "Avantaj": "Yarın Kapında",
         "Link": f"https://www.hepsiburada.com/ara?q={encoded_query}"},
        {"Mağaza": "Akakçe", "Puan": "📊 Analiz", "Avantaj": "Fiyat Karşılaştırma",
         "Link": f"https://www.akakce.com/arama/?q={encoded_query}"}
    ]

    tab1, tab2 = st.tabs(["🚀 Sonuçlar", "📤 Paylaş"])

    with tab1:
        st.write(f"**{search_query}** için tüm sonuçlar:")
        cols = st.columns(2)
        for i, item in enumerate(stores):
            with cols[i % 2]:
                st.markdown(f"""
                <div class="glass-card">
                    <b style="font-size:16px;">{item['Mağaza']}</b><br>
                    <span style="font-size:11px; opacity:0.6;">{item['Puan']}</span><br>
                    <span class="advantage-badge">{item['Avantaj']}</span>
                </div>
                """, unsafe_allow_html=True)
                st.link_button("Görüntüle", item['Link'], use_container_width=True)

    with tab2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.write("Arkadaşına Gönder")
        qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={encoded_query}"
        st.image(qr_url, width=150)
        st.link_button("WhatsApp ile Paylaş", f"https://wa.me/?text={search_query}%20fiyatlarına%20bak!",
                       use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# 6. ANA EKRANA EKLEME REHBERİ (YENİ ÖZELLİK)
st.write("")
with st.expander("📲 RadarX'i Telefonuna Uygulama Olarak Ekle"):
    st.markdown("""
    <div class="guide-box">
        <b>iPhone (Safari):</b><br>
        1. Alt kısımdaki <b>Paylaş</b> ikonuna dokunun.<br>
        2. Listeyi aşağı kaydırıp <b>Ana Ekrana Ekle</b> seçeneğini seçin.<br><br>
        <b>Android (Chrome):</b><br>
        1. Sağ üstteki <b>Üç Nokta (⋮)</b> ikonuna dokunun.<br>
        2. <b>Ana ekrana ekle</b> veya <b>Uygulamayı yükle</b> seçeneğini seçin.
    </div>
    """, unsafe_allow_html=True)

# 7. FOOTER
st.markdown(
    "<p style='text-align: center; opacity: 0.2; font-size: 10px; margin-top: 50px;'>RadarX Pro v8.0 | 2026</p>",
    unsafe_allow_html=True)