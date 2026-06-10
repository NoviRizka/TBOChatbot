from enum import Enum, auto
from engine import NLPEngine

class State(Enum):
    IDLE = auto()
    ORDERING = auto()
    CONFIRMATION = auto()
    PAYMENT = auto()

class BudayaFSM:
    def __init__(self):
        self.state = State.IDLE
        self.nlp = NLPEngine()
        self.cart = []
        self.response = ""

    def get_response(self):
        return self.response

    def calculate_total(self):
        return sum(item['price'] * item['qty'] for item in self.cart)

    def get_menu_text(self):
        teks_menu = "**Galeri Karya Budaya Nusantara:**\n\n"
        for key, data in self.nlp.menu_data.items():
            teks_menu += f"- **{key.capitalize()}** (Rp {data['price']:,}): *{data['desc']}*\n"
        teks_menu += "\nMari lestarikan budaya! Ketik pesananmu (contoh: 'Pesan 2 batik') atau ketik 'cerita [nama karya]' untuk tahu filosofinya."
        return teks_menu

    def reduce_cart(self, item_to_reduce, qty_to_remove):
        found = False
        message = ""
        for item in self.cart:
            if item['item'] == item_to_reduce:
                item['qty'] -= qty_to_remove
                found = True
                if item['qty'] <= 0:
                    self.cart.remove(item)
                    message = f"Karya {item_to_reduce.capitalize()} telah dihapus dari keranjang."
                else:
                    message = f"Jumlah {item_to_reduce.capitalize()} dikurangi {qty_to_remove}. Sisa: {item['qty']}."
                break
        
        if not found:
            message = f"Gagal: Karya {item_to_reduce.capitalize()} tidak ditemukan di keranjang Anda."
        return message

    def step(self, user_input=""):
        user_input = user_input.strip()
        intent = self.nlp.detect_intent(user_input)
        
        if intent == "RESET": 
            self.__init__()
            self.response = "Sistem di-reset. Halo! Mari dukung pengrajin lokal. Ketik 'galeri' untuk memulai."
            return

        if self.state == State.IDLE:
            self.state = State.ORDERING
            self.response = "Halo, pejuang budaya! Mau lihat karya kerajinan apa hari ini? Ketik 'galeri' untuk melihat pilihan, atau 'cerita [karya]' untuk tahu sejarahnya."
        
        elif self.state == State.ORDERING:
            if intent == "ASK_MENU":
                self.response = self.get_menu_text()
            
            elif intent == "ASK_STORY":
                found_item = None
                for key in self.nlp.menu_data.keys():
                    if key in user_input.lower():
                        found_item = key
                        break
                
                if found_item:
                    story = self.nlp.menu_data[found_item]['story']
                    source = self.nlp.menu_data[found_item]['source']
                    # Menambahkan sumber referensi pada output chat
                    self.response = f"**Filosofi {found_item.capitalize()}**\n{story}\n\n*(Sumber: {source})*\n\nTertarik melestarikannya? Ketik 'pesan 1 {found_item}'."
                else:
                    self.response = "Karya apa yang ingin kamu ketahui sejarahnya? Contoh: 'ceritakan sejarah wayang'."

            elif intent == "CANCEL_ALL":
                self.cart = []
                self.response = "Keranjang telah dikosongkan. Mau pesan karya yang lain?"
            elif intent == "REDUCE_ITEM":
                items_to_remove = self.nlp.parse_orders(user_input)
                if items_to_remove:
                    results = []
                    for itm in items_to_remove:
                        res = self.reduce_cart(itm['item'], itm['qty'])
                        results.append(res)
                    self.response = "\n".join(results)
                else:
                    self.response = "Karya apa yang ingin dibatalkan? Contoh: 'batalkan 1 batik'."
            elif intent == "CHECKOUT":
                if not self.cart:
                    self.response = "Keranjang apresiasimu masih kosong."
                else:
                    self.state = State.CONFIRMATION
                    self.response = f"Total donasi/pembelian: Rp {self.calculate_total():,}. Lanjut bayar? (Ya/Tidak)"
            else:
                new_orders = self.nlp.parse_orders(user_input)
                if new_orders:
                    for order in new_orders:
                        existing = next((i for i in self.cart if i['item'] == order['item']), None)
                        if existing:
                            existing['qty'] += order['qty']
                        else:
                            menu_info = self.nlp.menu_data[order['item']]
                            order.update({"price": menu_info['price'], "image": menu_info['image']})
                            self.cart.append(order)
                    self.response = "Karya ditambahkan ke keranjang. Ada lagi? (Ketik 'bayar' untuk selesai)"
                else:
                    self.response = "Maaf, saya tidak mengerti. Coba: 'pesan 2 batik' atau 'ceritakan tentang angklung'."

        elif self.state == State.CONFIRMATION:
            if intent == "YES":
                self.state = State.PAYMENT
                self.step() 
            elif intent == "NO":
                self.state = State.ORDERING
                self.response = "Baik, silakan tambah kerajinan lagi."
            else:
                self.response = "Tolong jawab dengan 'Ya' atau 'Tidak'."

        elif self.state == State.PAYMENT:
            total = self.calculate_total()
            self.response = f"Terima kasih! Pembayaran sebesar Rp {total:,} diterima. Kamu telah membantu melestarikan warisan budaya Nusantara!"
            self.state = State.IDLE