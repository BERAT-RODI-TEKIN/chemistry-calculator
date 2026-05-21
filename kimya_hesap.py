import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import re
import math
from collections import defaultdict

# ─── TEMA ───────────────────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

AVOGADRO = 6.02214076e23
RENK = {
    "bg":        "#0f1117",
    "panel":     "#1a1d27",
    "kart":      "#20243a",
    "kenar":     "#2d3155",
    "mavi":      "#4f6ef7",
    "mor":       "#7c5cbf",
    "yesil":     "#2ecc71",
    "sari":      "#f1c40f",
    "kirmizi":   "#e74c3c",
    "text":      "#e8eaf6",
    "text2":     "#8892b0",
    "accent":    "#64ffda",
}

# ─── ELEMENT VERİTABANI ──────────────────────────────────────────────────────
ELEMENTS = {
    'H':  {'isim':'Hidrojen',    'kutle':1.008,   'z':1,  'kat':'Ametal',    'grup':1,  'periyot':1, 'hal':'Gaz',  'elek':'1s¹'},
    'He': {'isim':'Helyum',      'kutle':4.003,   'z':2,  'kat':'Soy Gaz',   'grup':18, 'periyot':1, 'hal':'Gaz',  'elek':'1s²'},
    'Li': {'isim':'Lityum',      'kutle':6.941,   'z':3,  'kat':'Metal',     'grup':1,  'periyot':2, 'hal':'Katı', 'elek':'[He] 2s¹'},
    'Be': {'isim':'Berilyum',    'kutle':9.012,   'z':4,  'kat':'Metal',     'grup':2,  'periyot':2, 'hal':'Katı', 'elek':'[He] 2s²'},
    'B':  {'isim':'Bor',         'kutle':10.811,  'z':5,  'kat':'Metaloid',  'grup':13, 'periyot':2, 'hal':'Katı', 'elek':'[He] 2s² 2p¹'},
    'C':  {'isim':'Karbon',      'kutle':12.011,  'z':6,  'kat':'Ametal',    'grup':14, 'periyot':2, 'hal':'Katı', 'elek':'[He] 2s² 2p²'},
    'N':  {'isim':'Azot',        'kutle':14.007,  'z':7,  'kat':'Ametal',    'grup':15, 'periyot':2, 'hal':'Gaz',  'elek':'[He] 2s² 2p³'},
    'O':  {'isim':'Oksijen',     'kutle':15.999,  'z':8,  'kat':'Ametal',    'grup':16, 'periyot':2, 'hal':'Gaz',  'elek':'[He] 2s² 2p⁴'},
    'F':  {'isim':'Flor',        'kutle':18.998,  'z':9,  'kat':'Halojen',   'grup':17, 'periyot':2, 'hal':'Gaz',  'elek':'[He] 2s² 2p⁵'},
    'Ne': {'isim':'Neon',        'kutle':20.180,  'z':10, 'kat':'Soy Gaz',   'grup':18, 'periyot':2, 'hal':'Gaz',  'elek':'[He] 2s² 2p⁶'},
    'Na': {'isim':'Sodyum',      'kutle':22.990,  'z':11, 'kat':'Metal',     'grup':1,  'periyot':3, 'hal':'Katı', 'elek':'[Ne] 3s¹'},
    'Mg': {'isim':'Magnezyum',   'kutle':24.305,  'z':12, 'kat':'Metal',     'grup':2,  'periyot':3, 'hal':'Katı', 'elek':'[Ne] 3s²'},
    'Al': {'isim':'Alüminyum',   'kutle':26.982,  'z':13, 'kat':'Metal',     'grup':13, 'periyot':3, 'hal':'Katı', 'elek':'[Ne] 3s² 3p¹'},
    'Si': {'isim':'Silisyum',    'kutle':28.086,  'z':14, 'kat':'Metaloid',  'grup':14, 'periyot':3, 'hal':'Katı', 'elek':'[Ne] 3s² 3p²'},
    'P':  {'isim':'Fosfor',      'kutle':30.974,  'z':15, 'kat':'Ametal',    'grup':15, 'periyot':3, 'hal':'Katı', 'elek':'[Ne] 3s² 3p³'},
    'S':  {'isim':'Kükürt',      'kutle':32.065,  'z':16, 'kat':'Ametal',    'grup':16, 'periyot':3, 'hal':'Katı', 'elek':'[Ne] 3s² 3p⁴'},
    'Cl': {'isim':'Klor',        'kutle':35.453,  'z':17, 'kat':'Halojen',   'grup':17, 'periyot':3, 'hal':'Gaz',  'elek':'[Ne] 3s² 3p⁵'},
    'Ar': {'isim':'Argon',       'kutle':39.948,  'z':18, 'kat':'Soy Gaz',   'grup':18, 'periyot':3, 'hal':'Gaz',  'elek':'[Ne] 3s² 3p⁶'},
    'K':  {'isim':'Potasyum',    'kutle':39.098,  'z':19, 'kat':'Metal',     'grup':1,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 4s¹'},
    'Ca': {'isim':'Kalsiyum',    'kutle':40.078,  'z':20, 'kat':'Metal',     'grup':2,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 4s²'},
    'Fe': {'isim':'Demir',       'kutle':55.845,  'z':26, 'kat':'Metal',     'grup':8,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d⁶ 4s²'},
    'Cu': {'isim':'Bakır',       'kutle':63.546,  'z':29, 'kat':'Metal',     'grup':11, 'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d¹⁰ 4s¹'},
    'Zn': {'isim':'Çinko',       'kutle':65.38,   'z':30, 'kat':'Metal',     'grup':12, 'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d¹⁰ 4s²'},
    'Br': {'isim':'Brom',        'kutle':79.904,  'z':35, 'kat':'Halojen',   'grup':17, 'periyot':4, 'hal':'Sıvı', 'elek':'[Ar] 3d¹⁰ 4s² 4p⁵'},
    'Kr': {'isim':'Kripton',     'kutle':83.798,  'z':36, 'kat':'Soy Gaz',   'grup':18, 'periyot':4, 'hal':'Gaz',  'elek':'[Ar] 3d¹⁰ 4s² 4p⁶'},
    'Ag': {'isim':'Gümüş',       'kutle':107.868, 'z':47, 'kat':'Metal',     'grup':11, 'periyot':5, 'hal':'Katı', 'elek':'[Kr] 4d¹⁰ 5s¹'},
    'I':  {'isim':'İyot',        'kutle':126.904, 'z':53, 'kat':'Halojen',   'grup':17, 'periyot':5, 'hal':'Katı', 'elek':'[Kr] 4d¹⁰ 5s² 5p⁵'},
    'Ba': {'isim':'Baryum',      'kutle':137.327, 'z':56, 'kat':'Metal',     'grup':2,  'periyot':6, 'hal':'Katı', 'elek':'[Xe] 6s²'},
    'Au': {'isim':'Altın',       'kutle':196.967, 'z':79, 'kat':'Metal',     'grup':11, 'periyot':6, 'hal':'Katı', 'elek':'[Xe] 4f¹⁴ 5d¹⁰ 6s¹'},
    'Hg': {'isim':'Cıva',        'kutle':200.592, 'z':80, 'kat':'Metal',     'grup':12, 'periyot':6, 'hal':'Sıvı', 'elek':'[Xe] 4f¹⁴ 5d¹⁰ 6s²'},
    'Pb': {'isim':'Kurşun',      'kutle':207.2,   'z':82, 'kat':'Metal',     'grup':14, 'periyot':6, 'hal':'Katı', 'elek':'[Xe] 4f¹⁴ 5d¹⁰ 6s² 6p²'},
    'U':  {'isim':'Uranyum',     'kutle':238.029, 'z':92, 'kat':'Aktinit',   'grup':3,  'periyot':7, 'hal':'Katı', 'elek':'[Rn] 5f³ 6d¹ 7s²'},
    'Mn': {'isim':'Mangan',      'kutle':54.938,  'z':25, 'kat':'Metal',     'grup':7,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d⁵ 4s²'},
    'Co': {'isim':'Kobalt',      'kutle':58.933,  'z':27, 'kat':'Metal',     'grup':9,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d⁷ 4s²'},
    'Ni': {'isim':'Nikel',       'kutle':58.693,  'z':28, 'kat':'Metal',     'grup':10, 'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d⁸ 4s²'},
    'Cr': {'isim':'Krom',        'kutle':51.996,  'z':24, 'kat':'Metal',     'grup':6,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d⁵ 4s¹'},
    'Ti': {'isim':'Titanyum',    'kutle':47.867,  'z':22, 'kat':'Metal',     'grup':4,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d² 4s²'},
    'Sc': {'isim':'Skandiyum',   'kutle':44.956,  'z':21, 'kat':'Metal',     'grup':3,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d¹ 4s²'},
    'V':  {'isim':'Vanadyum',    'kutle':50.942,  'z':23, 'kat':'Metal',     'grup':5,  'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d³ 4s²'},
    'Ga': {'isim':'Galyum',      'kutle':69.723,  'z':31, 'kat':'Metal',     'grup':13, 'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d¹⁰ 4s² 4p¹'},
    'Ge': {'isim':'Germanyum',   'kutle':72.630,  'z':32, 'kat':'Metaloid',  'grup':14, 'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d¹⁰ 4s² 4p²'},
    'As': {'isim':'Arsenik',     'kutle':74.922,  'z':33, 'kat':'Metaloid',  'grup':15, 'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d¹⁰ 4s² 4p³'},
    'Se': {'isim':'Selenyum',    'kutle':78.971,  'z':34, 'kat':'Ametal',    'grup':16, 'periyot':4, 'hal':'Katı', 'elek':'[Ar] 3d¹⁰ 4s² 4p⁴'},
    'Rb': {'isim':'Rubidyum',    'kutle':85.468,  'z':37, 'kat':'Metal',     'grup':1,  'periyot':5, 'hal':'Katı', 'elek':'[Kr] 5s¹'},
    'Sr': {'isim':'Stronsiyum',  'kutle':87.62,   'z':38, 'kat':'Metal',     'grup':2,  'periyot':5, 'hal':'Katı', 'elek':'[Kr] 5s²'},
    'Xe': {'isim':'Ksenon',      'kutle':131.293, 'z':54, 'kat':'Soy Gaz',   'grup':18, 'periyot':5, 'hal':'Gaz',  'elek':'[Kr] 4d¹⁰ 5s² 5p⁶'},
    'Cs': {'isim':'Sezyum',      'kutle':132.905, 'z':55, 'kat':'Metal',     'grup':1,  'periyot':6, 'hal':'Katı', 'elek':'[Xe] 6s¹'},
    'Pt': {'isim':'Platin',      'kutle':195.084, 'z':78, 'kat':'Metal',     'grup':10, 'periyot':6, 'hal':'Katı', 'elek':'[Xe] 4f¹⁴ 5d⁹ 6s¹'},
}

def parse_formula(formula: str) -> dict:
    """H2O, Ca(OH)2, Fe2(SO4)3 gibi formülleri parçala"""
    def multiply_dict(d, factor):
        return {k: v * factor for k, v in d.items()}

    def parse_segment(seg: str, pos: int = 0):
        result = defaultdict(int)
        while pos < len(seg):
            if seg[pos] == '(':
                # parantez bul
                depth = 1
                start = pos + 1
                pos += 1
                while pos < len(seg) and depth > 0:
                    if seg[pos] == '(': depth += 1
                    elif seg[pos] == ')': depth -= 1
                    pos += 1
                inner, _ = parse_segment(seg[start:pos-1], 0)
                # katsayı
                num_start = pos
                while pos < len(seg) and seg[pos].isdigit():
                    pos += 1
                factor = int(seg[num_start:pos]) if num_start < pos else 1
                for el, cnt in multiply_dict(inner, factor).items():
                    result[el] += cnt
            elif seg[pos].isupper():
                # element sembolü
                start = pos
                pos += 1
                while pos < len(seg) and seg[pos].islower():
                    pos += 1
                sym = seg[start:pos]
                # sayı
                num_start = pos
                while pos < len(seg) and seg[pos].isdigit():
                    pos += 1
                count = int(seg[num_start:pos]) if num_start < pos else 1
                result[sym] += count
            else:
                pos += 1
        return dict(result), pos

    formula = formula.strip()
    if not formula:
        raise ValueError("Formül boş olamaz.")

    parsed, _ = parse_segment(formula)

    # bilinmeyen elementleri kontrol et
    unknown = [e for e in parsed if e not in ELEMENTS]
    if unknown:
        raise ValueError(f"Bilinmeyen element(ler): {', '.join(unknown)}")

    return parsed

def mol_kutlesi(formula: str) -> tuple[float, dict]:
    parsed = parse_formula(formula)
    total = sum(ELEMENTS[e]['kutle'] * cnt for e, cnt in parsed.items())
    return total, parsed

def format_sayi(sayi: float, basamak: int = 4) -> str:
    if sayi == 0:
        return "0"
    if abs(sayi) >= 1e6 or abs(sayi) < 1e-3:
        return f"{sayi:.{basamak}e}"
    return f"{sayi:.{basamak}f}".rstrip('0').rstrip('.')

# ─── ANA UYGULAMA ────────────────────────────────────────────────────────────
class KimyaApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("⚗  Kimya Hesap Makinesi  —  Profesyonel Sürüm")
        self.geometry("1100x750")
        self.minsize(900, 600)
        self.configure(fg_color=RENK["bg"])

        self.gecmis = []
        self._build_ui()

    # ─── LAYOUT ────────────────────────────────────────────────────────────
    def _build_ui(self):
        # Sol kenar çubuğu
        self.sidebar = ctk.CTkFrame(self, width=200, fg_color=RENK["panel"], corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="#12162b", corner_radius=12)
        logo_frame.pack(fill="x", padx=12, pady=(20, 10))
        ctk.CTkLabel(logo_frame, text="⚗", font=ctk.CTkFont(size=32)).pack(pady=(10, 0))
        ctk.CTkLabel(logo_frame, text="Kimya\nHesaplayıcı",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color=RENK["accent"]).pack(pady=(2, 10))

        # Menü butonları
        menular = [
            ("🧮  Mol Hesabı",         "mol"),
            ("⚗  Bileşik Analizi",     "bilesen"),
            ("🧪  Çözelti & Molarite", "cozum"),
            ("⚖  Stokiyometri",        "stokiy"),
            ("📋  Element Bilgisi",     "element"),
            ("📜  Hesap Geçmişi",       "gecmis"),
        ]
        self.nav_btns = {}
        btn_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        btn_frame.pack(fill="x", padx=8, pady=8)
        for text, key in menular:
            btn = ctk.CTkButton(btn_frame, text=text, anchor="w",
                                font=ctk.CTkFont(size=13),
                                fg_color="transparent",
                                text_color=RENK["text2"],
                                hover_color="#252945",
                                corner_radius=8, height=40,
                                command=lambda k=key: self.switch_page(k))
            btn.pack(fill="x", pady=2)
            self.nav_btns[key] = btn

        # Avogadro notu
        ctk.CTkLabel(self.sidebar,
                     text=f"Avogadro: 6.022×10²³\nGaz mol. hacmi: 22.4 L",
                     font=ctk.CTkFont(size=10),
                     text_color=RENK["text2"],
                     justify="left").pack(side="bottom", padx=12, pady=12)

        # İçerik alanı
        self.content = ctk.CTkFrame(self, fg_color=RENK["bg"], corner_radius=0)
        self.content.pack(side="left", fill="both", expand=True)

        # Sayfalar
        self.pages = {}
        for key in ["mol", "bilesen", "cozum", "stokiy", "element", "gecmis"]:
            frame = ctk.CTkScrollableFrame(self.content, fg_color=RENK["bg"],
                                           scrollbar_button_color=RENK["kenar"])
            frame.pack(fill="both", expand=True)
            self.pages[key] = frame

        self._build_mol_page()
        self._build_bilesen_page()
        self._build_cozum_page()
        self._build_stokiy_page()
        self._build_element_page()
        self._build_gecmis_page()

        self.switch_page("mol")

    def switch_page(self, key: str):
        for k, frame in self.pages.items():
            frame.pack_forget()
        self.pages[key].pack(fill="both", expand=True)
        for k, btn in self.nav_btns.items():
            btn.configure(
                fg_color=RENK["mavi"] if k == key else "transparent",
                text_color=RENK["text"] if k == key else RENK["text2"]
            )

    # ─── YARDIMCI ─────────────────────────────────────────────────────────
    def _baslik(self, parent, ikon, baslik, aciklama=""):
        f = ctk.CTkFrame(parent, fg_color=RENK["kart"], corner_radius=12)
        f.pack(fill="x", padx=20, pady=(20, 6))
        inner = ctk.CTkFrame(f, fg_color="transparent")
        inner.pack(fill="x", padx=16, pady=12)
        ctk.CTkLabel(inner, text=f"{ikon}  {baslik}",
                     font=ctk.CTkFont(size=18, weight="bold"),
                     text_color=RENK["accent"]).pack(anchor="w")
        if aciklama:
            ctk.CTkLabel(inner, text=aciklama,
                         font=ctk.CTkFont(size=12),
                         text_color=RENK["text2"]).pack(anchor="w", pady=(2, 0))
        return f

    def _kart(self, parent, pady=(6, 0)):
        f = ctk.CTkFrame(parent, fg_color=RENK["kart"], corner_radius=12)
        f.pack(fill="x", padx=20, pady=pady)
        return f

    def _label(self, parent, text, bold=False, color=None, size=13):
        ctk.CTkLabel(parent, text=text,
                     font=ctk.CTkFont(size=size, weight="bold" if bold else "normal"),
                     text_color=color or RENK["text"]).pack(anchor="w")

    def _entry(self, parent, placeholder="", width=None):
        e = ctk.CTkEntry(parent, placeholder_text=placeholder,
                         fg_color="#12162b", border_color=RENK["kenar"],
                         text_color=RENK["text"],
                         placeholder_text_color=RENK["text2"],
                         font=ctk.CTkFont(size=14),
                         height=38,
                         width=width or 0)
        return e

    def _btn(self, parent, text, cmd, color=None):
        return ctk.CTkButton(parent, text=text, command=cmd,
                             fg_color=color or RENK["mavi"],
                             hover_color=RENK["mor"],
                             font=ctk.CTkFont(size=14, weight="bold"),
                             height=42, corner_radius=10)

    def _sonuc_kutu(self, parent, title="Sonuç"):
        f = ctk.CTkFrame(parent, fg_color="#0d1025", corner_radius=10,
                         border_color=RENK["kenar"], border_width=1)
        f.pack(fill="x", padx=16, pady=(10, 14))
        ctk.CTkLabel(f, text=title, font=ctk.CTkFont(size=11),
                     text_color=RENK["text2"]).pack(anchor="w", padx=12, pady=(8, 0))
        txt = ctk.CTkTextbox(f, fg_color="transparent", text_color=RENK["accent"],
                             font=ctk.CTkFont(family="Courier New", size=14),
                             wrap="word", height=140,
                             border_width=0)
        txt.pack(fill="x", padx=12, pady=(4, 10))
        txt.configure(state="disabled")
        return txt

    def _yaz(self, txt_widget, content: str):
        txt_widget.configure(state="normal")
        txt_widget.delete("1.0", "end")
        txt_widget.insert("end", content)
        txt_widget.configure(state="disabled")

    def _gecmise_ekle(self, kategori: str, islem: str, sonuc: str):
        self.gecmis.append({"kat": kategori, "islem": islem, "sonuc": sonuc})
        self._gecmis_guncelle()

    # ─── 1. MOL HESABI ────────────────────────────────────────────────────
    def _build_mol_page(self):
        p = self.pages["mol"]
        self._baslik(p, "🧮", "Mol Hesabı",
                     "Kütle, mol sayısı, tanecik sayısı ve gaz hacmi dönüşümleri")

        k = self._kart(p)
        f = ctk.CTkFrame(k, fg_color="transparent")
        f.pack(fill="x", padx=16, pady=14)

        # Formül girişi
        ctk.CTkLabel(f, text="Kimyasal Formül  (örn: NaCl, H₂O, Fe₂O₃)",
                     font=ctk.CTkFont(size=13), text_color=RENK["text2"]).pack(anchor="w")
        self.mol_formul = self._entry(f, "H2O")
        self.mol_formul.pack(fill="x", pady=(4, 12))

        # İki sütun
        cols = ctk.CTkFrame(f, fg_color="transparent")
        cols.pack(fill="x")
        sol = ctk.CTkFrame(cols, fg_color="transparent")
        sol.pack(side="left", fill="x", expand=True, padx=(0, 8))
        sag = ctk.CTkFrame(cols, fg_color="transparent")
        sag.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(sol, text="Bilinen Değer", font=ctk.CTkFont(size=13),
                     text_color=RENK["text2"]).pack(anchor="w")
        self.mol_bilinen = self._entry(sol, "Sayısal değer girin")
        self.mol_bilinen.pack(fill="x", pady=(4, 0))

        ctk.CTkLabel(sag, text="Birim", font=ctk.CTkFont(size=13),
                     text_color=RENK["text2"]).pack(anchor="w")
        self.mol_birim = ctk.CTkOptionMenu(sag,
            values=["gram (g)", "mol", "tanecik sayısı", "litre gaz (0°C, 1atm)"],
            fg_color="#12162b", button_color=RENK["mavi"],
            font=ctk.CTkFont(size=13), height=38)
        self.mol_birim.pack(fill="x", pady=(4, 0))

        self._btn(f, "🔬  Tüm Değerleri Hesapla", self._calc_mol).pack(fill="x", pady=(14, 0))
        self.mol_sonuc = self._sonuc_kutu(k, "Hesaplama Sonuçları")

    def _calc_mol(self):
        try:
            formul = self.mol_formul.get().strip()
            deger_str = self.mol_bilinen.get().strip()
            birim = self.mol_birim.get()

            if not formul:
                raise ValueError("Lütfen bir kimyasal formül girin.")
            if not deger_str:
                raise ValueError("Lütfen bir değer girin.")

            deger = float(deger_str.replace(",", "."))
            M, parsed = mol_kutlesi(formul)

            # Mol hesapla
            if "gram" in birim:
                mol = deger / M
                kaynak = f"{deger} g"
            elif birim == "mol":
                mol = deger
                kaynak = f"{deger} mol"
            elif "tanecik" in birim:
                mol = deger / AVOGADRO
                kaynak = f"{format_sayi(deger)} tanecik"
            else:  # litre gaz
                mol = deger / 22.414
                kaynak = f"{deger} L gaz"

            gram = mol * M
            tanecik = mol * AVOGADRO
            litre = mol * 22.414

            # Element dökümü
            dokum = "\n".join(
                f"  {e}: {cnt} atom  →  {format_sayi(ELEMENTS[e]['kutle']*cnt)} g/mol"
                for e, cnt in parsed.items()
            )

            sonuc = (
                f"✦ Formül         : {formul}\n"
                f"✦ Mol Kütlesi    : {format_sayi(M)} g/mol\n"
                f"──────────────────────────────────────\n"
                f"  Verilen        : {kaynak}\n"
                f"──────────────────────────────────────\n"
                f"  Mol Sayısı     : {format_sayi(mol)} mol\n"
                f"  Kütle          : {format_sayi(gram)} g\n"
                f"  Tanecik Sayısı : {format_sayi(tanecik)}\n"
                f"  Gaz Hacmi      : {format_sayi(litre)} L  (STP)\n"
                f"──────────────────────────────────────\n"
                f"  Element Dökümü :\n{dokum}"
            )
            self._yaz(self.mol_sonuc, sonuc)
            self._gecmise_ekle("Mol", f"{formul} [{kaynak}]", f"{format_sayi(mol)} mol")
        except Exception as e:
            self._yaz(self.mol_sonuc, f"⚠  Hata: {e}")

    # ─── 2. BİLEŞİK ANALİZİ ─────────────────────────────────────────────
    def _build_bilesen_page(self):
        p = self.pages["bilesen"]
        self._baslik(p, "⚗", "Bileşik Analizi",
                     "Formül analizi, yüzde bileşim ve ampirik formül hesabı")

        # Formül analizi
        k1 = self._kart(p)
        f1 = ctk.CTkFrame(k1, fg_color="transparent")
        f1.pack(fill="x", padx=16, pady=14)
        ctk.CTkLabel(f1, text="Kimyasal Formül", font=ctk.CTkFont(size=13),
                     text_color=RENK["text2"]).pack(anchor="w")
        self.bi_formul = self._entry(f1, "örn: Ca(OH)2, Fe2(SO4)3, C6H12O6")
        self.bi_formul.pack(fill="x", pady=(4, 10))
        self._btn(f1, "⚗  Bileşiği Analiz Et", self._calc_bilesen).pack(fill="x")
        self.bi_sonuc = self._sonuc_kutu(k1, "Analiz Sonucu")

        # Ampirik formül
        k2 = self._kart(p, pady=(6, 20))
        f2 = ctk.CTkFrame(k2, fg_color="transparent")
        f2.pack(fill="x", padx=16, pady=14)
        ctk.CTkLabel(f2, text="Ampirik Formül Hesaplayıcı\n(Yüzde bileşimden formül bul)",
                     font=ctk.CTkFont(size=13), text_color=RENK["text2"]).pack(anchor="w")
        ctk.CTkLabel(f2, text="Element ve % kütlelerini girin (örn: C 40.0, H 6.7, O 53.3)",
                     font=ctk.CTkFont(size=11), text_color=RENK["text2"]).pack(anchor="w", pady=(4, 6))
        self.amp_giris = self._entry(f2, "C 40.0, H 6.7, O 53.3")
        self.amp_giris.pack(fill="x", pady=(0, 10))
        self._btn(f2, "🔎  Ampirik Formülü Bul", self._calc_ampirik,
                  color="#0f6e56").pack(fill="x")
        self.amp_sonuc = self._sonuc_kutu(k2, "Ampirik Formül")

    def _calc_bilesen(self):
        try:
            formul = self.bi_formul.get().strip()
            M, parsed = mol_kutlesi(formul)
            satirlar = [
                f"✦ Formül         : {formul}",
                f"✦ Mol Kütlesi    : {format_sayi(M)} g/mol",
                "──────────────────────────────────────",
                "  Element  Atom  Kütle(g/mol)   %Kütle",
                "──────────────────────────────────────",
            ]
            for e, cnt in parsed.items():
                ek = ELEMENTS[e]['kutle'] * cnt
                yuzde = (ek / M) * 100
                satirlar.append(f"  {e:<6}   {cnt:<5} {format_sayi(ek):<14} %{format_sayi(yuzde, 2)}")

            toplam_atom = sum(parsed.values())
            satirlar.append("──────────────────────────────────────")
            satirlar.append(f"  Toplam Atom Sayısı : {toplam_atom}")
            satirlar.append(f"  Farklı Element     : {len(parsed)}")
            self._yaz(self.bi_sonuc, "\n".join(satirlar))
            self._gecmise_ekle("Bileşik", formul, f"{format_sayi(M)} g/mol")
        except Exception as e:
            self._yaz(self.bi_sonuc, f"⚠  Hata: {e}")

    def _calc_ampirik(self):
        try:
            giris = self.amp_giris.get().strip()
            # "C 40.0, H 6.7, O 53.3" formatını parçala
            parcalar = re.findall(r'([A-Za-z]+)\s*([\d.]+)', giris)
            if not parcalar:
                raise ValueError("Format: 'C 40.0, H 6.7, O 53.3'")

            veriler = {}
            for sym, yuzde in parcalar:
                sym = sym.capitalize()
                if sym not in ELEMENTS:
                    raise ValueError(f"Bilinmeyen element: {sym}")
                veriler[sym] = float(yuzde)

            if abs(sum(veriler.values()) - 100) > 1:
                raise ValueError(f"Yüzdeler toplamı 100 olmalı. Şu an: {sum(veriler.values()):.1f}")

            # Mol oranları
            mol_oran = {e: v / ELEMENTS[e]['kutle'] for e, v in veriler.items()}
            min_mol = min(mol_oran.values())
            oran = {e: v / min_mol for e, v in mol_oran.items()}

            # Tam sayıya çevir (LCM yöntemi)
            def en_yakin_tam(x, tolerans=0.05):
                for d in range(1, 9):
                    if abs(x * d - round(x * d)) < tolerans:
                        return round(x * d), d
                return round(x), 1

            carpanlar = [en_yakin_tam(v)[1] for v in oran.values()]
            lcm = math.lcm(*carpanlar)
            tam_oran = {e: round(v * lcm) for e, v in oran.items()}

            formul_str = "".join(
                f"{e}{n if n > 1 else ''}" for e, n in tam_oran.items()
            )

            satirlar = [
                "✦ Ampirik Formül Hesabı",
                "──────────────────────────────────────",
                "  Element  %Kütle  Mol Oran  Tam Sayı",
                "──────────────────────────────────────",
            ]
            for e in veriler:
                satirlar.append(
                    f"  {e:<8} {veriler[e]:<8.2f} {oran[e]:<9.3f} {tam_oran[e]}"
                )
            satirlar.append("──────────────────────────────────────")
            satirlar.append(f"  Ampirik Formül : {formul_str}")
            try:
                M_amp, _ = mol_kutlesi(formul_str)
                satirlar.append(f"  Ampirik M.K.   : {format_sayi(M_amp)} g/mol")
            except:
                pass
            self._yaz(self.amp_sonuc, "\n".join(satirlar))
            self._gecmise_ekle("Ampirik", giris[:30], formul_str)
        except Exception as e:
            self._yaz(self.amp_sonuc, f"⚠  Hata: {e}")

    # ─── 3. ÇÖZELTI ──────────────────────────────────────────────────────
    def _build_cozum_page(self):
        p = self.pages["cozum"]
        self._baslik(p, "🧪", "Çözelti & Molarite",
                     "Molarite, seyreltme, karışım ve pH hesaplamaları")

        # Molarite
        k1 = self._kart(p)
        f1 = ctk.CTkFrame(k1, fg_color="transparent")
        f1.pack(fill="x", padx=16, pady=14)
        ctk.CTkLabel(f1, text="Molarite Hesabı  (c = n/V)",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=RENK["text"]).pack(anchor="w", pady=(0, 10))

        row1 = ctk.CTkFrame(f1, fg_color="transparent")
        row1.pack(fill="x")
        for lbl, attr in [("Mol Sayısı (mol)", "coz_mol"),
                           ("Hacim (L)", "coz_hacim"),
                           ("Molarite (M) [boş=hesapla]", "coz_molarite")]:
            c = ctk.CTkFrame(row1, fg_color="transparent")
            c.pack(side="left", fill="x", expand=True, padx=4)
            ctk.CTkLabel(c, text=lbl, font=ctk.CTkFont(size=11),
                         text_color=RENK["text2"]).pack(anchor="w")
            e = self._entry(c, "0")
            e.pack(fill="x", pady=(2, 0))
            setattr(self, attr, e)

        self._btn(f1, "🔬  Hesapla", self._calc_molarite).pack(fill="x", pady=(12, 0))
        self.coz_sonuc = self._sonuc_kutu(k1, "Çözelti Sonucu")

        # Seyreltme
        k2 = self._kart(p)
        f2 = ctk.CTkFrame(k2, fg_color="transparent")
        f2.pack(fill="x", padx=16, pady=14)
        ctk.CTkLabel(f2, text="Seyreltme  (c₁V₁ = c₂V₂)",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=RENK["text"]).pack(anchor="w", pady=(0, 10))

        row2 = ctk.CTkFrame(f2, fg_color="transparent")
        row2.pack(fill="x")
        for lbl, attr in [("c₁ Başlangıç Molarite (M)", "seyr_c1"),
                           ("V₁ Başlangıç Hacim (L)", "seyr_v1"),
                           ("c₂ Son Molarite (M)", "seyr_c2"),
                           ("V₂ Son Hacim (L) [?=hesapla]", "seyr_v2")]:
            c = ctk.CTkFrame(row2, fg_color="transparent")
            c.pack(side="left", fill="x", expand=True, padx=4)
            ctk.CTkLabel(c, text=lbl, font=ctk.CTkFont(size=11),
                         text_color=RENK["text2"]).pack(anchor="w")
            e = self._entry(c, "?" if "V₂" in lbl else "0")
            e.pack(fill="x", pady=(2, 0))
            setattr(self, attr, e)

        self._btn(f2, "💧  Seyreltmeyi Hesapla", self._calc_seyreltme,
                  color="#0f6e56").pack(fill="x", pady=(12, 0))
        self.seyr_sonuc = self._sonuc_kutu(k2, "Seyreltme Sonucu")

        # pH
        k3 = self._kart(p, pady=(6, 20))
        f3 = ctk.CTkFrame(k3, fg_color="transparent")
        f3.pack(fill="x", padx=16, pady=14)
        ctk.CTkLabel(f3, text="pH / pOH Hesabı",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=RENK["text"]).pack(anchor="w", pady=(0, 10))

        row3 = ctk.CTkFrame(f3, fg_color="transparent")
        row3.pack(fill="x")
        c1 = ctk.CTkFrame(row3, fg_color="transparent")
        c1.pack(side="left", fill="x", expand=True, padx=(0, 8))
        c2 = ctk.CTkFrame(row3, fg_color="transparent")
        c2.pack(side="left", fill="x", expand=True)

        ctk.CTkLabel(c1, text="[H⁺] konsantrasyonu (mol/L)",
                     font=ctk.CTkFont(size=11), text_color=RENK["text2"]).pack(anchor="w")
        self.ph_h = self._entry(c1, "1e-7")
        self.ph_h.pack(fill="x", pady=(2, 0))

        ctk.CTkLabel(c2, text="Veya pH değeri",
                     font=ctk.CTkFont(size=11), text_color=RENK["text2"]).pack(anchor="w")
        self.ph_val = self._entry(c2, "7")
        self.ph_val.pack(fill="x", pady=(2, 0))

        self._btn(f3, "⚡  pH Hesapla", self._calc_ph, color="#714b9e").pack(fill="x", pady=(12, 0))
        self.ph_sonuc = self._sonuc_kutu(k3, "pH Sonucu")

    def _calc_molarite(self):
        try:
            mol_s = self.coz_mol.get().strip()
            hac_s = self.coz_hacim.get().strip()
            mol_s_v = self.coz_molarite.get().strip()
            vals = [(mol_s, "mol"), (hac_s, "hacim"), (mol_s_v, "molarite")]
            # Hangisi boş?
            dolular = [(v, n) for v, n in vals if v and v != "0"]
            if len(dolular) < 2:
                raise ValueError("En az 2 değer girin.")
            n = float(mol_s.replace(",", ".")) if mol_s else None
            V = float(hac_s.replace(",", ".")) if hac_s else None
            c = float(mol_s_v.replace(",", ".")) if mol_s_v else None

            if n is None: n = c * V
            elif V is None: V = n / c
            else: c = n / V

            satirlar = [
                "✦ Molarite Hesabı",
                "──────────────────────────────",
                f"  Mol Sayısı  (n) : {format_sayi(n)} mol",
                f"  Hacim       (V) : {format_sayi(V)} L",
                f"  Molarite    (c) : {format_sayi(c)} M",
                "──────────────────────────────",
                f"  {format_sayi(c)} mol/L çözelti",
            ]
            self._yaz(self.coz_sonuc, "\n".join(satirlar))
            self._gecmise_ekle("Molarite", f"n={format_sayi(n)}, V={format_sayi(V)}", f"c={format_sayi(c)} M")
        except Exception as e:
            self._yaz(self.coz_sonuc, f"⚠  Hata: {e}")

    def _calc_seyreltme(self):
        try:
            c1 = float(self.seyr_c1.get().replace(",", "."))
            v1 = float(self.seyr_v1.get().replace(",", "."))
            c2_s = self.seyr_c2.get().strip()
            v2_s = self.seyr_v2.get().strip()

            if v2_s in ("", "?"):
                c2 = float(c2_s.replace(",", "."))
                v2 = (c1 * v1) / c2
                bilinmeyen = f"V₂ = {format_sayi(v2)} L"
            elif c2_s in ("", "?"):
                v2 = float(v2_s.replace(",", "."))
                c2 = (c1 * v1) / v2
                bilinmeyen = f"c₂ = {format_sayi(c2)} M"
            else:
                raise ValueError("c₂ veya V₂'den birini boş bırakın.")

            seyreltme_f = v2 / v1
            eklenecek_su = v2 - v1

            satirlar = [
                "✦ Seyreltme Hesabı  (c₁V₁ = c₂V₂)",
                "──────────────────────────────────────",
                f"  c₁ = {format_sayi(c1)} M    V₁ = {format_sayi(v1)} L",
                f"  c₂ = {format_sayi(c2 if 'c₂' in bilinmeyen else float(c2_s))} M    "
                f"V₂ = {format_sayi(v2 if 'V₂' in bilinmeyen else float(v2_s))} L",
                "──────────────────────────────────────",
                f"  ✦ {bilinmeyen}",
                f"  Seyreltme Faktörü : {format_sayi(seyreltme_f)}×",
                f"  Eklenecek Su      : {format_sayi(eklenecek_su)} L",
            ]
            self._yaz(self.seyr_sonuc, "\n".join(satirlar))
            self._gecmise_ekle("Seyreltme", f"c₁={c1}M, V₁={v1}L", bilinmeyen)
        except Exception as e:
            self._yaz(self.seyr_sonuc, f"⚠  Hata: {e}")

    def _calc_ph(self):
        try:
            h_s = self.ph_h.get().strip()
            ph_s = self.ph_val.get().strip()

            if h_s and h_s not in ("1e-7",):
                H = float(h_s.replace(",", "."))
                pH = -math.log10(H)
            elif ph_s:
                pH = float(ph_s.replace(",", "."))
                H = 10 ** (-pH)
            else:
                raise ValueError("[H⁺] veya pH değeri girin.")

            pOH = 14 - pH
            OH = 10 ** (-pOH)

            durum = "Nötr" if abs(pH - 7) < 0.01 else ("Asidik" if pH < 7 else "Bazik")
            emoji = "⚖" if durum == "Nötr" else ("🔴" if durum == "Asidik" else "🔵")

            satirlar = [
                f"✦ pH Analizi  →  {emoji} {durum}",
                "──────────────────────────────────────",
                f"  [H⁺]  : {format_sayi(H)} mol/L",
                f"  [OH⁻] : {format_sayi(OH)} mol/L",
                f"  pH    : {format_sayi(pH, 4)}",
                f"  pOH   : {format_sayi(pOH, 4)}",
                f"  pH + pOH = {format_sayi(pH + pOH, 2)}",
            ]
            self._yaz(self.ph_sonuc, "\n".join(satirlar))
            self._gecmise_ekle("pH", f"[H⁺]={format_sayi(H)}", f"pH={format_sayi(pH,4)}")
        except Exception as e:
            self._yaz(self.ph_sonuc, f"⚠  Hata: {e}")

    # ─── 4. STOKİYOMETRİ ─────────────────────────────────────────────────
    def _build_stokiy_page(self):
        p = self.pages["stokiy"]
        self._baslik(p, "⚖", "Stokiyometri",
                     "Denklem katsayılarına göre reaktif/ürün miktarı hesabı")

        k = self._kart(p, pady=(6, 20))
        f = ctk.CTkFrame(k, fg_color="transparent")
        f.pack(fill="x", padx=16, pady=14)

        ctk.CTkLabel(f, text="Stokiyometri Hesabı",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=RENK["text"]).pack(anchor="w", pady=(0, 4))
        ctk.CTkLabel(f, text="Bilinen madde verilerini girin, diğer maddenin miktarını hesaplayın.",
                     font=ctk.CTkFont(size=11), text_color=RENK["text2"]).pack(anchor="w", pady=(0, 12))

        # Bilinen madde
        b_frame = ctk.CTkFrame(f, fg_color="#12162b", corner_radius=10)
        b_frame.pack(fill="x", pady=(0, 8))
        ctk.CTkLabel(b_frame, text="  Bilinen Madde",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=RENK["accent"]).pack(anchor="w", padx=12, pady=(8, 4))
        row_b = ctk.CTkFrame(b_frame, fg_color="transparent")
        row_b.pack(fill="x", padx=12, pady=(0, 10))
        for lbl, attr in [("Formül", "stok_b_formul"), ("Katsayı", "stok_b_kat"),
                           ("Kütle (g) veya Mol", "stok_b_deger"), ("Birim", "stok_b_birim")]:
            c = ctk.CTkFrame(row_b, fg_color="transparent")
            c.pack(side="left", fill="x", expand=True, padx=4)
            ctk.CTkLabel(c, text=lbl, font=ctk.CTkFont(size=11),
                         text_color=RENK["text2"]).pack(anchor="w")
            if lbl == "Birim":
                w = ctk.CTkOptionMenu(c, values=["gram (g)", "mol"],
                                      fg_color="#1a1d27", button_color=RENK["mavi"],
                                      font=ctk.CTkFont(size=12), height=36)
                w.pack(fill="x", pady=(2, 0))
            else:
                w = self._entry(c, {"Formül":"H2", "Katsayı":"2", "Kütle (g) veya Mol":"4"}.get(lbl, ""))
                w.pack(fill="x", pady=(2, 0))
            setattr(self, attr, w)

        # Aranan madde
        a_frame = ctk.CTkFrame(f, fg_color="#12162b", corner_radius=10)
        a_frame.pack(fill="x", pady=(0, 10))
        ctk.CTkLabel(a_frame, text="  Aranan Madde",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color="#f1c40f").pack(anchor="w", padx=12, pady=(8, 4))
        row_a = ctk.CTkFrame(a_frame, fg_color="transparent")
        row_a.pack(fill="x", padx=12, pady=(0, 10))
        for lbl, attr in [("Formül", "stok_a_formul"), ("Katsayı", "stok_a_kat")]:
            c = ctk.CTkFrame(row_a, fg_color="transparent")
            c.pack(side="left", fill="x", expand=True, padx=4)
            ctk.CTkLabel(c, text=lbl, font=ctk.CTkFont(size=11),
                         text_color=RENK["text2"]).pack(anchor="w")
            w = self._entry(c, {"Formül":"H2O", "Katsayı":"2"}.get(lbl, ""))
            w.pack(fill="x", pady=(2, 0))
            setattr(self, attr, w)

        ctk.CTkLabel(f, text="Örnek: 2H₂ + O₂ → 2H₂O  (H₂ bilinen, H₂O aranan, katsayılar 2 ve 2)",
                     font=ctk.CTkFont(size=10), text_color=RENK["text2"]).pack(anchor="w", pady=(0, 8))
        self._btn(f, "⚖  Stokiyometrik Hesap Yap", self._calc_stokiy).pack(fill="x")
        self.stok_sonuc = self._sonuc_kutu(k, "Stokiyometri Sonucu")

    def _calc_stokiy(self):
        try:
            bf = self.stok_b_formul.get().strip()
            bk = float(self.stok_b_kat.get())
            bd = float(self.stok_b_deger.get().replace(",", "."))
            bb = self.stok_b_birim.get()
            af = self.stok_a_formul.get().strip()
            ak = float(self.stok_a_kat.get())

            M_b, _ = mol_kutlesi(bf)
            M_a, _ = mol_kutlesi(af)

            # Bilinen mol sayısı
            if "gram" in bb:
                mol_b = bd / M_b
            else:
                mol_b = bd

            # Stokiyometrik oran
            mol_a = mol_b * (ak / bk)
            gram_a = mol_a * M_a
            tanecik_a = mol_a * AVOGADRO
            litre_a = mol_a * 22.414

            satirlar = [
                "✦ Stokiyometrik Hesap",
                f"  {bk} mol {bf}  →  {ak} mol {af}",
                "──────────────────────────────────────",
                f"  Bilinen ({bf}):",
                f"    Mol   : {format_sayi(mol_b)} mol",
                f"    Kütle : {format_sayi(mol_b*M_b)} g",
                "──────────────────────────────────────",
                f"  Aranan ({af}):",
                f"    Mol            : {format_sayi(mol_a)} mol",
                f"    Kütle          : {format_sayi(gram_a)} g",
                f"    Tanecik Sayısı : {format_sayi(tanecik_a)}",
                f"    Gaz Hacmi      : {format_sayi(litre_a)} L",
            ]
            self._yaz(self.stok_sonuc, "\n".join(satirlar))
            self._gecmise_ekle("Stokiyometri", f"{bf}→{af}", f"{format_sayi(gram_a)} g")
        except Exception as e:
            self._yaz(self.stok_sonuc, f"⚠  Hata: {e}")

    # ─── 5. ELEMENT BİLGİSİ ──────────────────────────────────────────────
    def _build_element_page(self):
        p = self.pages["element"]
        self._baslik(p, "📋", "Element Bilgi Bankası",
                     "Periyodik tablodaki elementlerin detaylı özellikleri")

        k = self._kart(p, pady=(6, 20))
        f = ctk.CTkFrame(k, fg_color="transparent")
        f.pack(fill="x", padx=16, pady=14)

        ctk.CTkLabel(f, text="Element Sembolü veya Adı",
                     font=ctk.CTkFont(size=13), text_color=RENK["text2"]).pack(anchor="w")
        self.elem_giris = self._entry(f, "örn: Fe, Demir, Au, Altın")
        self.elem_giris.pack(fill="x", pady=(4, 10))
        self._btn(f, "🔍  Element Ara", self._search_element).pack(fill="x")
        self.elem_sonuc = self._sonuc_kutu(k, "Element Detayları")

        # Hızlı erişim
        ctk.CTkLabel(k, text="  Hızlı Erişim", font=ctk.CTkFont(size=11),
                     text_color=RENK["text2"]).pack(anchor="w", padx=12, pady=(4, 4))
        grid = ctk.CTkFrame(k, fg_color="transparent")
        grid.pack(fill="x", padx=12, pady=(0, 12))
        hizli = ['H','C','N','O','Na','Fe','Cu','Au','Ag','Ca','Cl','S','P','Al','Mg']
        for i, sym in enumerate(hizli):
            btn = ctk.CTkButton(grid, text=sym, width=52, height=36,
                                fg_color=RENK["kenar"], hover_color=RENK["mavi"],
                                font=ctk.CTkFont(size=13, weight="bold"),
                                corner_radius=8,
                                command=lambda s=sym: self._elem_hizli(s))
            btn.grid(row=i//8, column=i%8, padx=3, pady=3)

    def _elem_hizli(self, sym):
        self.elem_giris.delete(0, "end")
        self.elem_giris.insert(0, sym)
        self._search_element()

    def _search_element(self):
        q = self.elem_giris.get().strip()
        if not q:
            return
        # Sembol veya isim ara
        bulunan = None
        q_upper = q.capitalize()
        if q_upper in ELEMENTS:
            bulunan = (q_upper, ELEMENTS[q_upper])
        else:
            for sym, data in ELEMENTS.items():
                if data['isim'].lower() == q.lower() or data['isim'].lower().startswith(q.lower()):
                    bulunan = (sym, data)
                    break

        if not bulunan:
            self._yaz(self.elem_sonuc, f"⚠  '{q}' bulunamadı.\nMevcut elementler: {', '.join(ELEMENTS.keys())}")
            return

        sym, d = bulunan
        kat_renk = {'Metal':'🟡', 'Ametal':'🔵', 'Soy Gaz':'🟣',
                    'Halojen':'🟠', 'Metaloid':'🟢', 'Aktinit':'🔴'}.get(d['kat'], '⚪')

        satirlar = [
            f"  {sym}  ─  {d['isim']}",
            "══════════════════════════════════════",
            f"  Atom Numarası    : {d['z']}",
            f"  Mol Kütlesi      : {d['kutle']} g/mol",
            f"  Kategori         : {kat_renk} {d['kat']}",
            f"  Grup             : {d['grup']}   Periyot: {d['periyot']}",
            f"  Oda Sıcaklığı Hali: {d['hal']}",
            f"  Elektron Konfigürasyonu:",
            f"    {d['elek']}",
            "──────────────────────────────────────",
            f"  Avogadro × M.K.  : {format_sayi(d['kutle'] * AVOGADRO)} g",
            f"  1 mol kütlesi    : {d['kutle']} g",
        ]
        self._yaz(self.elem_sonuc, "\n".join(satirlar))

    # ─── 6. GEÇMİŞ ────────────────────────────────────────────────────────
    def _build_gecmis_page(self):
        p = self.pages["gecmis"]
        self._baslik(p, "📜", "Hesap Geçmişi", "Yapılan tüm hesaplamalar")

        k = self._kart(p, pady=(6, 20))
        f = ctk.CTkFrame(k, fg_color="transparent")
        f.pack(fill="x", padx=16, pady=14)

        self._btn(f, "🗑  Geçmişi Temizle", self._gecmisi_temizle,
                  color=RENK["kirmizi"]).pack(anchor="e")

        self.gecmis_kutu = ctk.CTkTextbox(k, fg_color="#0d1025",
                                           text_color=RENK["text"],
                                           font=ctk.CTkFont(family="Courier New", size=13),
                                           height=400, border_width=0)
        self.gecmis_kutu.pack(fill="x", padx=12, pady=(4, 12))
        self.gecmis_kutu.configure(state="disabled")

    def _gecmis_guncelle(self):
        self.gecmis_kutu.configure(state="normal")
        self.gecmis_kutu.delete("1.0", "end")
        for i, item in enumerate(reversed(self.gecmis), 1):
            self.gecmis_kutu.insert("end",
                f"[{i:03d}] {item['kat']:<14} │ {item['islem']:<30} │ {item['sonuc']}\n")
        self.gecmis_kutu.configure(state="disabled")

    def _gecmisi_temizle(self):
        self.gecmis.clear()
        self._gecmis_guncelle()

# ─── ÇALIŞTIR ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = KimyaApp()
    app.mainloop()
