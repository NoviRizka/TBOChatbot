import streamlit as st
import base64
import os
from fsm import BudayaFSM

# Fungsi untuk load gambar lokal sebagai Base64
def get_image_as_base64(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            data = f.read()
        return f"data:image/png;base64,{base64.b64encode(data).decode()}"
    return "" 

st.set_page_config(page_title="Toko Budaya Nusantara", layout="wide")

# Mengambil background gambar budaya
main_bg = get_image_as_base64("budaya.png")

# --- CUSTOM CSS UNTUK TAMPILAN PREMIUM ---
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,500;0,700;1,500&family=Poppins:wght@300;400;600&display=swap');

    .stApp {{
        background-color: #FFFFFF;
    }}

    html, body, [class*="css"] {{
        font-family: 'Poppins', sans-serif;
    }}
    
    h1, h2, h3, .stTabs [data-baseweb="tab"] {{
        font-family: 'Lora', serif !important;
        color: #5C3A21 !important; 
    }}

    /* =========================================
       UPGRADE 1: UI LANDING PAGE (HERO SECTION)
       ========================================= */
    .landing-wrapper {{
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        min-height: 75vh;
        background-image: url('{main_bg}');
        background-size: cover !important; 
        background-position: center center !important;
        background-repeat: no-repeat !important;
        border-radius: 25px;
        margin-top: 10px;
        border: 2px solid #DEB887;
        box-shadow: 0 20px 50px rgba(0,0,0,0.3);
        position: relative;
        overflow: hidden;
    }}

    .landing-overlay {{
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background: linear-gradient(to bottom, rgba(0,0,0,0.3), rgba(92, 58, 33, 0.8));
        z-index: 1;
    }}

    .landing-content {{
        position: relative;
        z-index: 2;
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 60px 40px;
        border-radius: 20px;
        text-align: center;
        max-width: 900px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        margin: 20px;
    }}

    .landing-title {{
        font-size: 4.5rem !important;
        margin-bottom: 15px;
        color: #FFFFFF !important; 
        text-shadow: 3px 3px 6px rgba(0,0,0,0.8);
        letter-spacing: 1px;
    }}
    
    .landing-subtitle {{
        font-size: 1.25rem;
        color: #FDF5E6;
        line-height: 1.6;
        font-weight: 300;
        text-shadow: 1px 1px 4px rgba(0,0,0,0.8);
    }}

    div[data-testid="stButton"] button[kind="primary"] {{
        background-color: #B22222 !important; 
        color: white !important;
        border: 2px solid #DEB887 !important;
        border-radius: 50px !important; 
        padding: 10px 40px !important;
        font-size: 1.3rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 8px 15px rgba(0,0,0,0.3) !important;
        margin-top: 10px;
    }}
    div[data-testid="stButton"] button[kind="primary"]:hover {{
        background-color: #8B0000 !important;
        transform: translateY(-4px) !important;
        box-shadow: 0 12px 20px rgba(0,0,0,0.5) !important;
        border-color: #FFF8DC !important;
    }}

    /* =========================================
       FIX STICKY 1: BANNER MELAYANG (DALAM APP)
       ========================================= */
    div[data-testid="stElementContainer"]:has(.hero-container) {{
        position: sticky !important;
        top: 2.8rem !important; 
        z-index: 9999 !important;
    }}

    .hero-container {{
        background-image: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.7)), url('{main_bg}');
        background-size: cover !important; 
        background-repeat: no-repeat !important;
        background-position: center center !important; 
        padding: 60px 30px; 
        border-radius: 15px;
        text-align: center;
        margin-bottom: 10px;
        border: 2px solid #DEB887;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4); 
    }}

    .hero-container h1 {{
        color: #FFFFFF !important;
        text-shadow: 2px 2px 8px rgba(0,0,0,1.0);
        margin-top: 0 !important;
        font-size: 2.5rem !important;
    }}
    
    .hero-container p {{
        color: #FDF5E6 !important;
        text-shadow: 1px 1px 5px rgba(0,0,0,1.0);
        margin: 0 !important;
        font-size: 1.1rem;
    }}

    /* =========================================
       FIX STICKY 2: MENU TAB MELAYANG 
       ========================================= */
    div[data-testid="stTabs"] > div:first-child {{
        position: sticky !important;
        top: 15.5rem !important; 
        z-index: 9998 !important; 
        background-color: #FFFFFF !important; 
        padding-top: 10px !important;
        padding-bottom: 10px !important;
        border-bottom: 2px solid #DEB887 !important;
    }}

    /* Card Gallery & Profile */
    .menu-card {{
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        text-align: center;
        border-top: 5px solid #8B4513;
        transition: transform 0.3s ease;
        margin-bottom: 20px;
    }}
    .menu-card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 8px 20px rgba(139, 69, 19, 0.2);
    }}
    
    .menu-img {{
        width: 100%;
        height: 160px;
        object-fit: contain !important;
        background-color: #FAFAFA;
        border-radius: 10px;
        margin-bottom: 15px;
        padding: 5px; 
    }}

    .cart-box {{
        background-color: #FFF8DC;
        border: 2px dashed #8B4513;
        padding: 15px;
        border-radius: 10px;
    }}
    
    .stButton>button[kind="secondary"] {{
        border-radius: 8px;
        background-color: #8B4513;
        color: white;
        transition: 0.3s;
        border: none;
    }}
    .stButton>button[kind="secondary"]:hover {{
        background-color: #A0522D;
        color: white;
    }}
    
    div[data-testid="stExpander"] {{
        border: 1px solid #DEB887;
        border-radius: 10px;
        background-color: #FFF8DC;
        margin-bottom: 20px;
    }}
</style>
""", unsafe_allow_html=True)

# --- LOGIKA SESSION STATE ---
if 'started' not in st.session_state:
    st.session_state.started = False

if 'bot' not in st.session_state:
    st.session_state.bot = BudayaFSM()
    st.session_state.bot.step()
    st.session_state.history = [{"role": "assistant", "content": st.session_state.bot.get_response()}]
    st.session_state.last_cart_count = 0

# --- TAMPILAN 1: LANDING PAGE ---
if not st.session_state.started:
    st.markdown("""
    <div class="landing-wrapper">
        <div class="landing-overlay"></div>
        <div class="landing-content">
            <h1 class="landing-title">Toko Budaya Nusantara</h1>
            <p class="landing-subtitle">
                <i>"Melestarikan jejak karsa dan karya leluhur untuk generasi masa depan."</i><br><br>
                Sebuah ruang apresiasi untuk menjelajahi keindahan mahakarya pengrajin lokal, memahami filosofi kuno di balik setiap pola, dan turut serta menjaga nyala api keberagaman budaya Indonesia.
            </p>
        </div>
    </div>
    <br>
    """, unsafe_allow_html=True)
    
    _, col_btn, _ = st.columns([1, 1, 1])
    with col_btn:
        if st.button("Jelajahi Galeri Budaya ➔", use_container_width=True, type="primary"):
            st.session_state.started = True
            st.rerun()

# --- TAMPILAN 2: APLIKASI UTAMA ---
else:
    st.markdown("""
    <div class="hero-container">
        <h1>Warisan Budaya Nusantara</h1>
        <p>Jelajahi keindahan karya pengrajin lokal Indonesia</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["💬 Chat Asisten", "🖼️ Galeri Karya", "📖 Cerita Nusantara"])

    # --- TAB 1: CHATBOT ---
    with tab1:
        col_chat, col_info = st.columns([2, 1.2], gap="large")
        
        with col_info:
            st.markdown("<h3 style='text-align: center;'>🛒 Kantong Belanja</h3>", unsafe_allow_html=True)
            
            if st.session_state.bot.cart:
                total = 0
                for item in st.session_state.bot.cart:
                    subtotal = item['price'] * item['qty']
                    total += subtotal
                    st.markdown(f"**{item['item'].capitalize()}** (x{item['qty']}) — Rp {subtotal:,}")
                
                st.divider()
                st.metric("Total Apresiasi", f"Rp {total:,}")
                
                if st.button("Kosongkan Keranjang", use_container_width=True):
                    st.session_state.bot.cart = []
                    st.rerun()
            else:
                st.info("Keranjangmu masih kosong. Coba pesan sesuatu lewat chat!")

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("↩️ Keluar / Reset", use_container_width=True):
                st.session_state.clear()
                st.rerun()

        with col_chat:
            chat_container = st.container(height=450, border=True)
            with chat_container:
                for msg in st.session_state.history:
                    with st.chat_message(msg["role"]):
                        st.markdown(msg["content"])
            
            if prompt := st.chat_input("Ketik pesan (contoh: 'Pesan 1 batik')"):
                st.session_state.history.append({"role": "user", "content": prompt})
                
                with st.spinner("Asisten sedang mengetik..."):
                    st.session_state.bot.step(prompt)
                    bot_reply = st.session_state.bot.get_response()
                
                st.session_state.history.append({"role": "assistant", "content": bot_reply})
                
                current_count = len(st.session_state.bot.cart)
                if current_count > st.session_state.last_cart_count:
                    st.toast("✅ Karya berhasil ditambahkan!", icon="🎨")
                    st.session_state.last_cart_count = current_count
                
                if "Terima kasih! Pembayaran" in bot_reply:
                    st.balloons()
                
                st.rerun()

    # --- TAB 2: GALERI ---
    with tab2:
        st.markdown("<h2 style='text-align: center; margin-bottom: 30px;'>Katalog Kerajinan Lokal</h2>", unsafe_allow_html=True)
        menu_items = st.session_state.bot.nlp.menu_data
        cols = st.columns(3)
        
        for index, (key, data) in enumerate(menu_items.items()):
            with cols[index % 3]:
                img_b64 = get_image_as_base64(data['image'])
                img_tag = f'<img src="{img_b64}" class="menu-img">' if img_b64 else '<div class="menu-img" style="background:#eee; display:flex; align-items:center; justify-content:center;">🖼️ No Image</div>'
                
                st.markdown(f"""
                <div class="menu-card">
                    {img_tag}
                    <div style="font-family: 'Lora', serif; font-size: 20px; font-weight: bold; color: #5C3A21;">{key.capitalize()}</div>
                    <div style="font-size: 14px; color: #666; margin: 10px 0;">{data['desc']}</div>
                    <div style="background: #FFF8DC; padding: 5px; border-radius: 15px; font-weight: bold; color: #B22222;">Rp {data['price']:,}</div>
                </div>
                """, unsafe_allow_html=True)
                
                with st.expander("📜 Filosofi & Sejarah"):
                    st.write(data['story'])
                    st.caption(f"Sumber: {data['source']}")

    # --- TAB 3: CERITA BUDAYA INDONESIA (1 GAMBAR UTAMA) ---
    with tab3:
        st.markdown("<h2 style='text-align: center; margin-bottom: 20px;'>Pesona Budaya Indonesia</h2>", unsafe_allow_html=True)
        
        # 1 Gambar Utama menggunakan URL Unsplash bertema Indonesia/Bali
        img_url = "https://images.unsplash.com/photo-1518548419970-58e3b4079ab2?w=1200&auto=format&fit=crop&q=80"
        
        st.markdown(f"""
        <div style="text-align: center; margin-bottom: 30px;">
            <img src="{img_url}" style="width: 100%; max-height: 450px; object-fit: cover; border-radius: 15px; box-shadow: 0 8px 25px rgba(0,0,0,0.15);">
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="background-color: #FFF8DC; padding: 35px; border-radius: 15px; border-left: 10px solid #8B4513; margin-bottom: 30px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
            <p style="font-size: 1.15rem; color: #444; line-height: 1.8; margin-bottom: 20px; text-align: justify;">
                Indonesia adalah hamparan mahakarya agung yang dilukis oleh Sang Pencipta di bentangan garis khatulistiwa. Lebih dari sekadar gugusan belasan ribu pulau, negeri ini adalah rumah bagi ribuan suku bangsa, bahasa, dan tradisi yang hidup berdampingan dalam harmoni <strong>Bhinneka Tunggal Ika</strong>. Setiap sudut Nusantara menyimpan ceritanya sendiri, diwariskan dari generasi ke generasi sejak zaman leluhur.
            </p>
            <p style="font-size: 1.15rem; color: #444; line-height: 1.8; margin-bottom: 0; text-align: justify;">
                Kekayaan Nusantara tercermin kuat dalam setiap ayunan langkah para penari keraton, tiupan syahdu seruling bambu, goresan malam pada selembar kain batik, hingga ketukan palu pada pahatan kayu yang sarat akan filosofi kehidupan. Melestarikan budaya Indonesia bukan hanya sekadar tentang menjaga warisan masa lalu di dalam etalase museum, melainkan memastikan bahwa identitas, kebijaksanaan, dan jiwa bangsa ini tetap menyala untuk menerangi langkah peradaban kita di masa depan.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.divider()
        m1, m2, m3 = st.columns(3)
        m1.metric("Kepulauan", "17.000+", "Terbentang di Khatulistiwa")
        m2.metric("Suku Bangsa", "1.340+", "Bersatu dalam Keberagaman")
        m3.metric("Bahasa Daerah", "718+", "Melestarikan Identitas")