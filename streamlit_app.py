import streamlit as st
import requests
from io import BytesIO
from PIL import Image

st.set_page_config(page_title="Two Images Side-by-Side", layout="wide")

st.title("Menampilkan Dua Gambar dalam 1 Baris")

# URLs gambar
urls = [
    "https://tailoredmd.com/wp-content/uploads/2024/09/large-shutterstock_2284950873-1024x1024.jpg",
    "https://drramjimehrotra.com/wp-content/uploads/2022/09/Women-Heart-Disease-min-resize.png",
]

st.markdown("Gambar diambil langsung dari URL dan ditampilkan berdampingan.")

# Tampilkan dua gambar berdampingan menggunakan columns
col1, col2 = st.columns(2)
col1.image(urls[0], use_column_width=True, caption="Gambar 1")
col2.image(urls[1], use_column_width=True, caption="Gambar 2")

st.write("---")

# Opsi untuk membuat gabungan (kombinasi horizontal) dan menyediakan tombol unduh
if st.checkbox("Tampilkan dan unduh gambar gabungan (horizontal)"):
    try:
        imgs = []
        for u in urls:
            r = requests.get(u, timeout=30)
            r.raise_for_status()
            imgs.append(Image.open(BytesIO(r.content)).convert("RGBA"))

        # menyamakan tinggi gambar ke tinggi maksimum
        target_h = max(im.height for im in imgs)
        resized = []
        for im in imgs:
            if im.height != target_h:
                w = int(im.width * (target_h / im.height))
                im = im.resize((w, target_h), Image.LANCZOS)
            resized.append(im)

        total_w = sum(im.width for im in resized)
        out = Image.new('RGBA', (total_w, target_h), (255, 255, 255, 255))
        x = 0
        for im in resized:
            out.paste(im, (x, 0), im)
            x += im.width

        # Tampilkan hasil gabungan
        st.image(out, use_column_width=True, caption="Gambar Gabungan (1 baris)")

        # Tombol unduh
        buf = BytesIO()
        out.convert('RGB').save(buf, format='PNG')
        buf.seek(0)
        st.download_button("Unduh gambar gabungan (PNG)", data=buf, file_name="combined_row.png", mime="image/png")
    except Exception as e:
        st.error(f"Gagal membuat gambar gabungan: {e}")

st.write("Petunjuk: Jalankan aplikasi ini dengan perintah:\n`streamlit run streamlit_app.py` pada folder proyek.")
