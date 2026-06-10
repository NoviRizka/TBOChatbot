import re

class NLPEngine:
    def __init__(self):
        # Database Menu: Ditambahkan sumber referensi resmi
        self.menu_data = {
            "batik": {
                "price": 150000, "image": "batik.jpg", "desc": "Kain motif tradisional Nusantara",
                "story": "Batik diakui sebagai Warisan Kemanusiaan untuk Budaya Lisan dan Nonbendawi pada 2 Oktober 2009. Setiap motifnya digambar dengan canting dan malam, mengandung filosofi mendalam tentang siklus kehidupan manusia.",
                "source": "UNESCO - Intangible Cultural Heritage (2009)"
            },
            "wayang": {
                "price": 250000, "image": "wayang.jpg", "desc": "Kerajinan kulit tokoh pewayangan",
                "story": "Wayang kulit terbuat dari lembaran kulit kerbau. Seni pertunjukan ini bukan sekadar hiburan, melainkan media penyampaian nilai moral dan spiritual melalui epik kuno seperti Ramayana dan Mahabharata.",
                "source": "UNESCO - Masterpiece of Oral and Intangible Heritage of Humanity (2003)"
            },
            "angklung": {
                "price": 75000, "image": "angklung.jpg", "desc": "Alat musik bambu khas Sunda",
                "story": "Angklung menghasilkan suara saat digoyangkan. Filosofinya sangat indah: harmoni kehidupan hanya bisa tercipta jika kita saling bekerja sama, karena satu angklung hanya memegang satu nada.",
                "source": "UNESCO - Representative List of the Intangible Cultural Heritage (2010)"
            },
            "ukiran": {
                "price": 120000, "image": "ukiran.jpg", "desc": "Hiasan pahatan kayu khas Jepara",
                "story": "Seni ukir Jepara sudah ada sejak zaman pemerintahan Ratu Kalinyamat di abad ke-16. Motif daun dan bunga yang sering digunakan melambangkan keharmonisan manusia dengan alam semesta.",
                "source": "Kementerian Pendidikan dan Kebudayaan RI - Warisan Budaya Takbenda"
            }
        }

        self.re_number = r"\b(\d+)\b"
        menu_keys = "|".join(self.menu_data.keys())
        self.re_menu = rf"\b({menu_keys})\b"
        self.re_split = r"[,.]|\bdan\b|\b&\b"

        self.re_cancel_all = r"\b(batalkan semua|hapus semua|reset keranjang|kosongkan)\b"
        self.re_reduce = r"\b(batalkan|kurangi|tidak jadi|hapus|cancel)\b"

    def _parse_single_segment(self, text):
        text = text.lower().strip()

        item_match = re.search(self.re_menu, text)
        if not item_match:
            return None

        item_key = item_match.group(1)
        qty_match = re.search(self.re_number, text)
        qty = int(qty_match.group(1)) if qty_match else 1

        return {
            "item": item_key,
            "qty": qty,
            "price": self.menu_data[item_key]['price'],
            "image": self.menu_data[item_key]['image']
        }

    def parse_orders(self, full_text):
        segments = re.split(self.re_split, full_text)
        found_orders = []
        for segment in segments:
            if segment.strip():
                order = self._parse_single_segment(segment)
                if order:
                    found_orders.append(order)
        return found_orders

    def detect_intent(self, text):
        text = text.lower()
        if re.search(r"\b(reset|ulang|batal semua)\b", text):
            return "RESET"
        if re.search(self.re_cancel_all, text):
            return "CANCEL_ALL"
        if re.search(self.re_reduce, text):
            return "REDUCE_ITEM"
        if re.search(r"(galeri|menu|daftar|apa saja|jual apa|list|karya)", text):
            return "ASK_MENU"
        if re.search(r"\b(cerita|filosofi|sejarah|info|tentang)\b", text):
            return "ASK_STORY"
        if re.search(r"\b(selesai|bayar|checkout|cukup)\b", text):
            return "CHECKOUT"
        if re.search(r"\b(ya|yes|oke|betul|siap|baik)\b", text):
            return "YES"
        if re.search(r"\b(tidak|enggak|batal|no|salah)\b", text):
            return "NO"
        return "UNKNOWN"