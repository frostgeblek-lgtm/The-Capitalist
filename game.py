import tkinter as tk
from tkinter import messagebox
import random
from datetime import datetime, timedelta

class WallStreetTycoonApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📈 Wall Street Tycoon: Neo-Empire Terminal v7.0-Professional")
        self.root.geometry("1260x900")  
        self.root.configure(bg="#060b13")

        # --- JALUR WAKTU & KALENDER ---
        self.hari = 1
        self.total_hari = 31  
        self.tanggal_awal = datetime(1990, 1, 1)
        self.umur = 20  

        # --- DATA FINANSIAL KAS & MAKRO ---
        self.dana_tunai = 50000000.0  
        self.bank_deposit = 0.0
        self.bank_pinjaman = 0.0
        self.bunga_deposit_tahunan = 0.06  
        self.bunga_pinjaman_tahunan = 0.12 
        self.market_sentiment = 75 
        self.inflasi_rate = 3.2     

        # --- MASTER SYSTEM INSTRUMEN INVESTASI ---
        self.harga_aset = self.generate_100_real_assets()
        self.portofolio = {k: 0 for k in self.harga_aset.keys()}

        # --- 5 PILAR AKADEMIK DENGAN 40 JURUSAN PER PILAR (TOTAL 200 JURUSAN NYATA) ---
        self.nama_edu = ["SMA / SMK Setara", "Diploma", "Sarjana (S1)", "Magister (S2)", "Doktor (S3)", "Postdoktoral"]
        self.biaya_edu = [0, 20000000, 50000000, 90000000, 160000000, 250000000]
        self.tingkat_edu = 0  
        self.jurusan_aktif = "Umum / Belum Memilih"

        self.database_jurusan = {
            "Diploma": [
                "D3 Akuntansi Sektor Publik", "D3 Manajemen Pemasaran Digital", "D3 Administrasi Bisnis", "D3 Teknik Informatika",
                "D3 Hubungan Masyarakat", "D3 Perhotelan dan Pariwisata", "D3 Perbankan Syariah", "D3 Perpajakan",
                "D3 Logistik Bisnis", "D3 Analisis Kimia", "D3 Kebidanan", "D3 Keperawatan", "D3 Teknik Sipil Bangunan",
                "D3 Desain Grafis Komunikasi", "D3 Penyiaran Radio/TV", "D3 Sistem Informasi Akuntansi", "D3 Teknik Mesin Industri",
                "D3 Manajemen Transportasi", "D3 Kearsipan Digital", "D3 Kesekretariatan Eksekutif", "D3 Administrasi Keuangan",
                "D3 Teknik Otomotif", "D3 Manajemen Kuliner", "D3 Budidaya Perikanan", "D3 Arsitektur Lanskap",
                "D3 Rekam Medis", "D3 Instrumentasi Medis", "D3 Teknik Elektronika", "D3 Manajemen Ritel",
                "D3 Desain Busana Mode", "D3 Pengolahan Limbah", "D3 Teknik Komunikasi Jaringan", "D3 Agribisnis Perkebunan",
                "D3 Keamanan Siber Terapan", "D3 Fotografi Komersial", "D3 E-Commerce Bisnis", "D3 Animasi 2D/3D",
                "D3 Bahasa Mandarin Bisnis", "D3 Bahasa Inggris Bisnis", "D3 Hukum Litigasi Dasar"
            ],
            "Sarjana (S1)": [
                "S1 Ilmu Komputer", "S1 Sistem Informasi", "S1 Teknik Elektro", "S1 Akuntansi", "S1 Manajemen Finansial",
                "S1 Ilmu Hukum", "S1 Kedokteran Umum", "S1 Teknik Sipil", "S1 Hubungan Internasional", "S1 Ilmu Komunikasi",
                "S1 Statistika Terapan", "S1 Teknik Industri", "S1 Psikologi Organisasi", "S1 Sastra Inggris",
                "S1 Arsitektur Bina", "S1 Teknik Komputer", "S1 Manajemen Bisnis Internasional", "S1 Ekonomi Pembangunan",
                "S1 Bioinformatika", "S1 Teknologi Pangan", "S1 Teknik Mesin", "S1 Matematika Murni", "S1 Aktuaria Risiko",
                "S1 Desain Komunikasi Visual", "S1 Teknik Lingkungan", "S1 Farmasi Klinis", "S1 Ilmu Politik",
                "S1 Sosiologi Industri", "S1 Geologi Perminyakan", "S1 Teknik Kimia", "S1 Astronomi Astrofisika",
                "S1 Kriminologi Forensik", "S1 Manajemen Perhotelan", "S1 Agroteknologi", "S1 Bisnis Digital",
                "S1 Rekayasa Perangkat Lunak", "S1 Sains Data Finansial", "S1 Hubungan Masyarakat Strategy", "S1 Antropologi Budaya",
                "S1 Logistik Maritim"
            ],
            "Magister (S2)": [
                "S2 Magister Manajemen (MBA)", "S2 Magister Akuntansi", "S2 Magister Hukum Bisnis", "S2 Magister Kenotariatan",
                "S2 Teknik Informatika Korporat", "S2 Data Science Analytics", "S2 Ilmu Komunikasi Korporasi", "S2 Magister Psikologi",
                "S2 Hubungan Internasional Strategis", "S2 Teknik Industri Logistik", "S2 Ekonomi Finansial Makro", "S2 Magister Teknik Sipil",
                "S2 Administrasi Publik Kebijakan", "S2 Manajemen Risiko Strategis", "S2 Magister Teknik Komputer", "S2 Ilmu Administrasi Bisnis",
                "S2 Bioteknologi Terapan", "S2 Biomedis Kedokteran", "S2 Magister Arsitektur Urban", "S2 Teknologi Pendidikan Digital",
                "S2 Teknik Perminyakan Energi", "S2 Cyber Security Strategis", "S2 Manajemen Energi Baru", "S2 Kesehatan Masyarakat",
                "S2 Farmasi Industri", "S2 Magister Matematika Aktuaria", "S2 Filsafat Kontemporer", "S2 Kriminologi Manajemen",
                "S2 Perencanaan Wilayah Kota", "S2 Teknik Kimia Material", "S2 Studi Konflik & Perdamaian", "S2 Manajemen Rantai Pasok",
                "S2 Arkeologi Lanskap", "S2 Magister Ilmu Lingkungan", "S2 Linguistik Komputasional", "S2 Sastra Interkultural",
                "S2 Agribisnis Korporat", "S2 Sains Komputasi Kuantum", "S2 FinTech Manajemen", "S2 AI Rekayasa Otomasi"
            ],
            "Doktor (S3)": [
                "S3 Doktor Ilmu Komputer Advanced", "S3 Doktor Manajemen Strategis Ekonomi", "S3 Doktor Filsafat Finansial", "S3 Doktor Hukum Internasional",
                "S3 Doktor Akuntansi Forensik", "S3 Doktor Rekayasa Sistem Siber", "S3 Doktor Bioinformatika Kanker", "S3 Doktor Politik Makro",
                "S3 Doktor Statistika Matematika Kuantum", "S3 Doktor Struktur Sipil Ekstrem", "S3 Doktor Teknik Material Nano", "S3 Doktor Neurosains Kognitif",
                "S3 Doktor Manajemen Risiko Korporasi", "S3 Doktor Ekonomi Pembangunan Global", "S3 Doktor Kebijakan Energi Makro", "S3 Doktor Psikologi Sosial Industri",
                "S3 Doktor Antropologi Digital", "S3 Doktor Hubungan Internasional Kontemporer", "S3 Doktor Geopolitik Strategis", "S3 Doktor Kecerdasan Buatan Terapan",
                "S3 Doktor Sistem Informasi Strategis", "S3 Doktor Teknik Elektro Otomasi", "S3 Doktor Farmakologi Klinis Molekular", "S3 Doktor Ilmu Lingkungan Global",
                "S3 Doktor Manajemen Rantai Pasok Global", "S3 Doktor Sosiologi Struktural", "S3 Doktor Kriminologi Makro", "S3 Doktor Teknologi Pangan Mutakhir",
                "S3 Doktor Komunikasi Massa Global", "S3 Doktor Arsitektur Berkelanjutan", "S3 Doktor Fisika Teoretis Partikel", "S3 Doktor Astronomi Galaksi",
                "S3 Doktor Geologi Tambang Dalam", "S3 Doktor Agrikultur Presisi", "S3 Doktor Hidrologi Wilayah", "S3 Doktor Hukum Hak Kekayaan Intelektual",
                "S3 Doktor Bisnis Ekosistem Digital", "S3 Doktor Genetika Modifikasi", "S3 Doktor Keamanan Nasional Strategis", "S3 Doktor Rekayasa Kuantum Komputasi"
            ],
            "Postdoktoral": [
                "Postdoc Research in Quantum Artificial Intelligence", "Postdoc Research in Global Financial Crises & Macro-Economy", "Postdoc Research in Computational Neuro-Financing", "Postdoc Research in Constitutional International Law Merger",
                "Postdoc Research in Advanced Nano-Materials Engineering", "Postdoc Research in Bio-Genetic Algorithm Security", "Postdoc Research in Planetary Exploration Systems", "Postdoc Research in Autonomous Cyber-Defense Infrastructure",
                "Postdoc Research in High-Frequency Algorithmic Trading Systems", "Postdoc Research in Sustainable Energy Megastructures", "Postdoc Research in Deep-Tech Venture Capital Validation", "Postdoc Research in Pandemics Macro-Economic Impact",
                "Postdoc Research in Molecular Pharmacology Engineering", "Postdoc Research in Geo-Political Weaponization of Data", "Postdoc Research in Smart-City Cryptographic Protocols", "Postdoc Research in Behavioral Economics of Crypto Assets",
                "Postdoc Research in Deep-Sea Resource Extraction Architecture", "Postdoc Research in Renewable Hydrogen Reactor Networks", "Postdoc Research in Next-Gen Microprocessor Semiconductor Physics", "Postdoc Research in Aerospace Computational Fluid Dynamics",
                "Postdoc Research in Meta-verse Structural Economics", "Postdoc Research in Cognitive Robotics & Automation Ethics", "Postdoc Research in Food Security Bio-Cloning", "Postdoc Research in Applied Nuclear Fusion Socio-Economics",
                "Postdoc Research in Predictive Crime Modeling via Deep Learning", "Postdoc Research in Urban Megalopolis Traffic Logistics Systems", "Postdoc Research in Micro-Financing Models for Space Habitats", "Postdoc Research in Carbon Capture Corporate Tax Integration",
                "Postdoc Research in International Trade Embargo Simulation Models", "Postdoc Research in Digital Currency Sovereign Integration Security", "Postdoc Research in Clinical Gene Therapy Ethics & Compliance", "Postdoc Research in Statistical Arbitrage in Volatile Markets",
                "Postdoc Research in Optoelectronic Networks Infrastructure", "Postdoc Research in Non-Linear Economic Dynamics", "Postdoc Research in Marine Ecosystem Restoration Bio-Engineering", "Postdoc Research in Climatology Predictive Data Analytics",
                "Postdoc Research in Blockchain Scalability Consensus Mechanisms", "Postdoc Research in Advanced Applied Graph Theory for Social Networks", "Postdoc Research in Supply-Chain Decoupling Trade Resilience", "Postdoc Research in Supercomputing Cloud Hyper-Scale Performance"
            ]
        }

        # --- SISTEM PEKERJAAN: TOTAL 80 JABATAN BARU YANG BERSTRUKTUR TIER DAN SYARAT KETat ---
        self.master_pekerjaan = self.generate_extensive_career_ladder()
        self.pekerjaan_hari_ini = []
        self.pekerjaan_aktif = {
            "nama": "Fresh Graduate Intern", "gaji": 3000000, "live": 1500000, 
            "tier": 0, "req_edu_level": 0, "req_jurusan_keywords": [], "req_prev_jabatan": []
        }
        self.xp = 0
        self.acak_bursa_kerja_harian()

        # --- SISTEM REAL ESTATE ---
        self.daftar_real_estate = {
            "Kos-kosan Melati Citra": {"harga": 45000000, "income": 250000},
            "Ruko Pasar Modern BSD": {"harga": 90000000, "income": 550000},
            "Apartemen Studio Kalibata": {"harga": 150000000, "income": 950000},
            "Minimarket Waralaba Jaya": {"harga": 280000000, "income": 1800000},
            "Cafe Aesthetic Senopati": {"harga": 400000000, "income": 2700000},
            "SPBU Pertamina Digital": {"harga": 750000000, "income": 5500005},
            "Penthouse SCBD Luxury": {"harga": 1200000000, "income": 9000000},
            "Gudang E-Commerce Bekasi": {"harga": 1800000000, "income": 14500000}
        }
        self.real_estate_milik = {k: 0 for k in self.daftar_real_estate.keys()}

        # --- BANKING & SURAT BERHARGA ---
        self.obligasi_aktif = {
            "SBN Sukuk Retail SBN-01": {"harga": 10000000, "bunga_harian": 15000, "jumlah": 0},
            "Corp Bond TBASIN High-Yield": {"harga": 25000000, "bunga_harian": 45000, "jumlah": 0}
        }
        self.p2p_pendanaan = 0.0
        self.p2p_rate_harian = 0.0005  

        # --- SISTEM ALIANSI RELASI: TOTAL 30 RELASI DENGAN 3 RELASI AWAL GRATIS ---
        self.relasi = {
            # --- 3 RELASI GRATIS SEJAK AWAL GAME ---
            "Ibu Kandung Tercinta": {
                "poin": 80, "perk": "Suntikan Motivasi Harian & Doa Restu (+3 XP/Hari)", 
                "syarat_teks": "Koneksi Hubungan: Keluarga Inti Gratis", "tipe_syarat": "gratis", "min_val": 0
            },
            "Budi (Sahabat Masa Kecil)": {
                "poin": 60, "perk": "Pinjaman Darurat Likuiditas Tanpa Bunga", 
                "syarat_teks": "Koneksi Hubungan: Teman Baik Gratis", "tipe_syarat": "gratis", "min_val": 0
            },
            "Clara (Pacar Sejak Kuliah)": {
                "poin": 50, "perk": "Dukungan Mental Finansial Bisnis", 
                "syarat_teks": "Koneksi Hubungan: Pasangan Hidup Gratis", "tipe_syarat": "gratis", "min_val": 0
            },
            # --- JARINGAN BISNIS ELITE (BERBAYAR & BERSYARAT) ---
            "Prof. Bambang (Akademisi)": {
                "poin": 0, "perk": "Diskon UKT Pendidikan 25%", 
                "syarat_teks": "Syarat: Pendidikan minimal Diploma", "tipe_syarat": "edu", "min_val": 1
            },
            "Siska (Headhunter HR Executive)": {
                "poin": 0, "perk": "Akses Peluang Rekrutmen Langsung", 
                "syarat_teks": "Syarat: Memiliki minimal 20 Keahlian XP", "tipe_syarat": "xp", "min_val": 20
            },
            "Ko Afuk (Bandar Pasar Saham)": {
                "poin": 0, "perk": "Bocoran Gerak Aset Intraday", 
                "syarat_teks": "Syarat: Memiliki Tunai Rp 60jt", "tipe_syarat": "cash", "min_val": 60000000
            },
            "Anton (Developer Properti Korporat)": {
                "poin": 0, "perk": "Diskon Pembelian Properti 10%", 
                "syarat_teks": "Syarat: Memiliki minimal 1 unit Real Estate", "tipe_syarat": "properti", "min_val": 1
            },
            "Lord Luhut (The King Maker)": {
                "poin": 0, "perk": "Regulasi Keuangan Menguntungkan Pemain", 
                "syarat_teks": "Syarat: Net Worth Rp 500 Juta & S2", "tipe_syarat": "luhut", "min_val": 500000000
            },
            "Hendra (CEO Capital Venture)": {
                "poin": 0, "perk": "Dividen Tambahan Pendanaan P2P +5%", 
                "syarat_teks": "Syarat: Net Worth Rp 200 Juta", "tipe_syarat": "nw", "min_val": 200000000
            },
            "Rian (VP Digital Bank)": {
                "poin": 0, "perk": "Bunga Simpanan Tabungan Naik 2%", 
                "syarat_teks": "Syarat: Saldo Tabungan Rp 50 Juta", "tipe_syarat": "depo", "min_val": 50000000
            },
            "Diana (Konsultan Pajak Global)": {
                "poin": 0, "perk": "Potongan Biaya Hidup Bulanan 15%", 
                "syarat_teks": "Syarat: Memiliki Gelar Magister (S2)", "tipe_syarat": "edu", "min_val": 3
            },
            "Irwan (Direktur Tambang Batubara)": {
                "poin": 0, "perk": "Bocoran Harga Sektor Komoditas", 
                "syarat_teks": "Syarat: Memiliki Aset COMM_SECTOR", "tipe_syarat": "has_asset", "min_val": "COMM_"
            },
            "Suryadi (Ketua Kadin Daerah)": {
                "poin": 0, "perk": "Gaji Seluruh Jabatan Ditambah +10%", 
                "syarat_teks": "Syarat: Memiliki 3 Unit Real Estate", "tipe_syarat": "properti", "min_val": 3
            },
            "Erick (Menteri BUMN Terminal)": {
                "poin": 0, "perk": "Bunga Pinjaman Kredit Turun 4%", 
                "syarat_teks": "Syarat: Net Worth Rp 1 Miliar", "tipe_syarat": "nw", "min_val": 1000000000
            },
            "Tanadi (Konglomerat Properti SCBD)": {
                "poin": 0, "perk": "Income Properti Penthouse Naik 30%", 
                "syarat_teks": "Syarat: Memiliki Properti SCBD Luxury", "tipe_syarat": "has_re", "min_val": "Penthouse SCBD Luxury"
            },
            "Jessica (Whale Trader Crypto)": {
                "poin": 0, "perk": "Stabilitas Harga Token Kripto", 
                "syarat_teks": "Syarat: Memiliki Aset CRYP_TOKEN", "tipe_syarat": "has_asset", "min_val": "CRYP_"
            },
            "William (Direktur IDX Bursa)": {
                "poin": 0, "perk": "Biaya Transaksi Saham IDX Gratis", 
                "syarat_teks": "Syarat: Memiliki Gelar S1", "tipe_syarat": "edu", "min_val": 2
            },
            "Gandi (Pialang Wall Street)": {
                "poin": 0, "perk": "Biaya Saham US Terpangkas Setengah", 
                "syarat_teks": "Syarat: Dana Tunai Rp 150 Juta", "tipe_syarat": "cash", "min_val": 150000000
            },
            "Cynthia (Direktur Hukum Korporasi)": {
                "poin": 0, "perk": "Aman dari Semua Kenaikan Inflasi", 
                "syarat_teks": "Syarat: Memiliki Keahlian 50 XP", "tipe_syarat": "xp", "min_val": 50
            },
            "Ahmad (Ketua Lembaga Amil SBN)": {
                "poin": 0, "perk": "Kupon Hasil Obligasi SBN Naik +10%", 
                "syarat_teks": "Syarat: Memiliki Lembar SBN", "tipe_syarat": "has_ob", "min_val": "SBN Sukuk Retail SBN-01"
            },
            "Brando (Youtuber Gaming Ternama)": {
                "poin": 0, "perk": "Popularitas Naik (+5 XP Per Hari)", 
                "syarat_teks": "Syarat: Dana Tunai Rp 40 Juta", "tipe_syarat": "cash", "min_val": 40000000
            },
            "Sita (Kurator Seni Internasional)": {
                "poin": 0, "perk": "Net Worth Dikompensasikan Naik +2%", 
                "syarat_teks": "Syarat: Gelar Doktor (S3)", "tipe_syarat": "edu", "min_val": 4
            },
            "Fahri (Ketua Koalisi Parlemen)": {
                "poin": 0, "perk": "Imun Terhadap Berita Sentimen Negatif", 
                "syarat_teks": "Syarat: Net Worth Rp 750 Juta", "tipe_syarat": "nw", "min_val": 750000000
            },
            "Riko (Spesialis Keamanan Siber AI)": {
                "poin": 0, "perk": "Sistem Trading Terlindungi Total", 
                "syarat_teks": "Syarat: Pendidikan minimal S1", "tipe_syarat": "edu", "min_val": 2
            },
            "Nadia (Pemilik Maskapai Komersial)": {
                "poin": 0, "perk": "Mengurangi Biaya Hidup 20%", 
                "syarat_teks": "Syarat: Memiliki Gudang E-Commerce", "tipe_syarat": "has_re", "min_val": "Gudang E-Commerce Bekasi"
            },
            "Taufik (Pialang Komoditas Sawit)": {
                "poin": 0, "perk": "Profit CPO Sawit Berlipat Ganda", 
                "syarat_teks": "Syarat: Dana Tunai Rp 90 Juta", "tipe_syarat": "cash", "min_val": 90000000
            },
            "Veronika (Modal Ventura Partner)": {
                "poin": 0, "perk": "Akses P2P Yield Naik Menjadi 0.1%/Hari", 
                "syarat_teks": "Syarat: Memiliki Keahlian 80 XP", "tipe_syarat": "xp", "min_val": 80
            },
            "Amir (Ketua Komite Arbitrase)": {
                "poin": 0, "perk": "Pinjaman Kredit Maksimal Naik 2x Lipat", 
                "syarat_teks": "Syarat: Pendidikan minimal S2", "tipe_syarat": "edu", "min_val": 3
            },
            "Kevin (Managing Director Hedge Fund)": {
                "poin": 0, "perk": "Bocoran Mutlak Aset Premium US", 
                "syarat_teks": "Syarat: Net Worth Rp 2 Miliar", "tipe_syarat": "nw", "min_val": 2000000000
            },
            "Eko (Ketua Konsorsium Maritim)": {
                "poin": 0, "perk": "Pendapatan Pasif Minimarket Naik +20%", 
                "syarat_teks": "Syarat: Memiliki Minimarket Waralaba", "tipe_syarat": "has_re", "min_val": "Minimarket Waralaba Jaya"
            }
        }

        self.prev_dana_tunai = self.dana_tunai
        self.prev_net_worth = self.hitung_net_worth()
        self.berita_hari_ini = []
        self.generate_massive_daily_news()

        # --- PANEL UTAMA ---
        self.sidebar_frame = tk.Frame(self.root, bg="#0b111e", width=290, highlightbackground="#1e293b", highlightthickness=1)
        self.sidebar_frame.pack(side="left", fill="y")
        self.sidebar_frame.pack_propagate(False)

        self.main_container = tk.Frame(self.root, bg="#060b13")
        self.main_container.pack(side="right", fill="both", expand=True)
        
        self.buka_lobby_screen()

    # --- GENERATOR DATA PERMAINAN ---
    def generate_100_real_assets(self):
        pool = ["AAPL", "MSFT", "NVDA", "TSLA", "GOOGL", "BBCA", "TLKM", "BMRI", "ASII", "GOTO", "BTC", "ETH", "SOL", "BNB", "XRP", "EMAS_ANTAM", "PERAK", "TEMBAGA", "MINYAK_BUMI", "CPO_SAWIT"]
        dict_aset = {}
        for name in pool:
            dict_aset[name] = random.randint(5000000, 45000000) if "BTC" in name or "EMAS" in name else random.randint(2000, 400000)
        counter = 1
        while len(dict_aset) < 100:
            nama_sintetis = f"{random.choice(['US_STOCK', 'IDX_CORP', 'CRYP_TOKEN', 'COMM_SECTOR'])}_{counter:02d}"
            if nama_sintetis not in dict_aset: dict_aset[nama_sintetis] = random.randint(5000, 250000)
            counter += 1
        return dict_aset

    def generate_extensive_career_ladder(self):
        # Struktur data 80 pekerjaan ber-Tier & bersyarat ganda (Gelar/Jurusan + Jabatan Sebelumnya)
        raw_jobs = [
            # TIER 1: Lowongan entry level lulusan Diploma / S1
            {"nama": "Junior Accountant Staff", "gaji": 6000000, "live": 3000000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Akuntansi", "Bisnis", "Keuangan"], "req_prev_jabatan": []},
            {"nama": "IT Support Engineer", "gaji": 6500000, "live": 3200000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Informatika", "Komputer", "Sistem"], "req_prev_jabatan": []},
            {"nama": "Legal Associate Intern", "gaji": 7000000, "live": 3500000, "tier": 1, "req_edu_level": 2, "req_jurusan_keywords": ["Hukum"], "req_prev_jabatan": []},
            {"nama": "Data Entry Analyst", "gaji": 5800000, "live": 2800000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Statistika", "Data", "Informatika"], "req_prev_jabatan": []},
            {"nama": "Public Relations Officer", "gaji": 6200000, "live": 3100000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Hubungan", "Komunikasi", "Sastra"], "req_prev_jabatan": []},
            {"nama": "Junior Tax Consultant", "gaji": 6800000, "live": 3300000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Akuntansi", "Perpajakan"], "req_prev_jabatan": []},
            {"nama": "Cyber Security Trainee", "gaji": 7500000, "live": 3800000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Informatika", "Keamanan", "Komputer"], "req_prev_jabatan": []},
            {"nama": "Digital Marketing Specialist", "gaji": 6400000, "live": 3000000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Manajemen", "Pemasaran", "Bisnis"], "req_prev_jabatan": []},
            {"nama": "Junior Civil Engineer", "gaji": 7200000, "live": 3600000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Sipil", "Arsitektur"], "req_prev_jabatan": []},
            {"nama": "Asisten Apoteker", "gaji": 5500000, "live": 2500000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Farmasi", "Kimia"], "req_prev_jabatan": []},
            {"nama": "Junior FX Trader", "gaji": 8500000, "live": 4500000, "tier": 1, "req_edu_level": 2, "req_jurusan_keywords": ["Finansial", "Ekonomi", "Akuntansi"], "req_prev_jabatan": []},
            {"nama": "Risk Management Trainee", "gaji": 7800000, "live": 4000000, "tier": 1, "req_edu_level": 2, "req_jurusan_keywords": ["Manajemen", "Aktuaria", "Statistika"], "req_prev_jabatan": []},
            {"nama": "HR Operational Staff", "gaji": 6000000, "live": 3000000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Psikologi", "Administrasi", "Manajemen"], "req_prev_jabatan": []},
            {"nama": "Junior Brand Executive", "gaji": 6700000, "live": 3200000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Manajemen", "Komunikasi", "Bisnis"], "req_prev_jabatan": []},
            {"nama": "Logistics Administrator", "gaji": 5900000, "live": 2900000, "tier": 1, "req_edu_level": 1, "req_jurusan_keywords": ["Logistik", "Transportasi", "Manajemen"], "req_prev_jabatan": []},

            # TIER 2: Jabatan Supervisor / Senior (Butuh naik dari Tier 1)
            {"nama": "Senior Corporate Accountant", "gaji": 14000000, "live": 6000000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Akuntansi", "Keuangan"], "req_prev_jabatan": ["Junior Accountant Staff", "Junior Tax Consultant"]},
            {"nama": "DevOps Infrastructure Lead", "gaji": 16000000, "live": 7000000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Informatika", "Komputer"], "req_prev_jabatan": ["IT Support Engineer", "Cyber Security Trainee"]},
            {"nama": "Senior Data Scientist", "gaji": 18000000, "live": 8000000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Data", "Statistika", "Ilmu Komputer"], "req_prev_jabatan": ["Data Entry Analyst", "IT Support Engineer"]},
            {"nama": "Corporate Legal Counsel", "gaji": 15000000, "live": 6500000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Hukum"], "req_prev_jabatan": ["Legal Associate Intern"]},
            {"nama": "Strategic PR Manager", "gaji": 13500000, "live": 5800000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Komunikasi", "Hubungan"], "req_prev_jabatan": ["Public Relations Officer", "Junior Brand Executive"]},
            {"nama": "Senior Risk Analyst", "gaji": 17000000, "live": 7500000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Manajemen", "Aktuaria", "Statistika"], "req_prev_jabatan": ["Risk Management Trainee", "Junior FX Trader"]},
            {"nama": "Senior Civil Project Lead", "gaji": 15500000, "live": 6800000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Sipil", "Arsitektur"], "req_prev_jabatan": ["Junior Civil Engineer"]},
            {"nama": "Industrial Pharma Consultant", "gaji": 14500000, "live": 6200000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Farmasi", "Kimia"], "req_prev_jabatan": ["Asisten Apoteker"]},
            {"nama": "Hedge Fund Senior Trader", "gaji": 22000000, "live": 10000000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Finansial", "Ekonomi", "Matematika"], "req_prev_jabatan": ["Junior FX Trader"]},
            {"nama": "HR BP Supervisor", "gaji": 13000000, "live": 5500000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Psikologi", "Manajemen"], "req_prev_jabatan": ["HR Operational Staff"]},
            {"nama": "Supply Chain Strategist", "gaji": 14000000, "live": 6000000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Logistik", "Industri"], "req_prev_jabatan": ["Logistics Administrator"]},
            {"nama": "Senior Cyber Auditor", "gaji": 17500000, "live": 7800000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Keamanan", "Informatika"], "req_prev_jabatan": ["Cyber Security Trainee"]},
            {"nama": "Asset Management Associate", "gaji": 19000000, "live": 8500000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Finansial", "Ekonomi", "Akuntansi"], "req_prev_jabatan": ["Junior FX Trader", "Junior Accountant Staff"]},
            {"nama": "Digital Product Manager", "gaji": 16500000, "live": 7200000, "tier": 2, "req_edu_level": 2, "req_jurusan_keywords": ["Bisnis", "Informatika", "Sistem"], "req_prev_jabatan": ["Digital Marketing Specialist", "IT Support Engineer"]},
            {"nama": "Quantitative Analyst Associate", "gaji": 24000000, "live": 11000000, "tier": 2, "req_edu_level": 3, "req_jurusan_keywords": ["Matematika", "Statistika", "Data"], "req_prev_jabatan": ["Data Entry Analyst", "Junior FX Trader"]},

            # TIER 3: Level Kepala Divisi / Head Of / AVP (Wajib dari Tier 2)
            {"nama": "Head of Corporate Finance", "gaji": 45000000, "live": 18000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["MBA", "Akuntansi", "Finansial"], "req_prev_jabatan": ["Senior Corporate Accountant", "Asset Management Associate"]},
            {"nama": "VP of Engineering Infrastructure", "gaji": 52000000, "live": 22000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Informatika", "Komputer", "Rekayasa"], "req_prev_jabatan": ["DevOps Infrastructure Lead", "Digital Product Manager"]},
            {"nama": "Chief Risk Officer (CRO)", "gaji": 49000000, "live": 20000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Risiko", "Manajemen", "FinTech"], "req_prev_jabatan": ["Senior Risk Analyst", "Quantitative Analyst Associate"]},
            {"nama": "Head of Legal Litigations", "gaji": 42000000, "live": 16000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Hukum", "Kenotariatan"], "req_prev_jabatan": ["Corporate Legal Counsel"]},
            {"nama": "Director of Data Intelligence", "gaji": 55000000, "live": 24000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Data", "Analytics", "AI"], "req_prev_jabatan": ["Senior Data Scientist", "Quantitative Analyst Associate"]},
            {"nama": "Head of Human Capital Capital", "gaji": 38000000, "live": 15000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Psikologi", "Manajemen"], "req_prev_jabatan": ["HR BP Supervisor"]},
            {"nama": "Principal Quantitative Strategist", "gaji": 65000000, "live": 28000000, "tier": 3, "req_edu_level": 4, "req_jurusan_keywords": ["Kuantum", "Matematika", "Sains"], "req_prev_jabatan": ["Quantitative Analyst Associate", "Hedge Fund Senior Trader"]},
            {"nama": "VP of Cyber Security Security", "gaji": 58000000, "live": 25000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Cyber", "Keamanan", "Informatika"], "req_prev_jabatan": ["Senior Cyber Auditor", "DevOps Infrastructure Lead"]},
            {"nama": "Head of Global Supply Chain", "gaji": 41000000, "live": 17000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Rantai Pasok", "Logistik"], "req_prev_jabatan": ["Supply Chain Strategist"]},
            {"nama": "Director of Medical & Pharma Ops", "gaji": 48000000, "live": 19000000, "tier": 3, "req_edu_level": 4, "req_jurusan_keywords": ["Kedokteran", "Biomedis", "Farmasi"], "req_prev_jabatan": ["Industrial Pharma Consultant"]},
            {"nama": "Head of Asset Allocation", "gaji": 60000000, "live": 26000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Finansial", "FinTech", "Ekonomi"], "req_prev_jabatan": ["Asset Management Associate", "Hedge Fund Senior Trader"]},
            {"nama": "VP of Corporate Communications", "gaji": 40000000, "live": 16000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Komunikasi", "Hubungan"], "req_prev_jabatan": ["Strategic PR Manager"]},
            {"nama": "Director of Infrastructure Design", "gaji": 46000000, "live": 18500000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Sipil", "Arsitektur"], "req_prev_jabatan": ["Senior Civil Project Lead"]},
            {"nama": "Head of Venture Capital Incubation", "gaji": 53000000, "live": 23000000, "tier": 3, "req_edu_level": 3, "req_jurusan_keywords": ["Manajemen", "Bisnis", "FinTech"], "req_prev_jabatan": ["Asset Management Associate", "Digital Product Manager"]},
            {"nama": "Principal Macro Economist", "gaji": 57000000, "live": 25000000, "tier": 3, "req_edu_level": 4, "req_jurusan_keywords": ["Ekonomi", "Finansial"], "req_prev_jabatan": ["Senior Risk Analyst", "Hedge Fund Senior Trader"]},

            # TIER 4: C-LEVEL EXECUTIVE (Wajib dari Tier 3)
            {"nama": "Chief Financial Officer (CFO)", "gaji": 120000000, "live": 45000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Manajemen", "Akuntansi", "Finansial"], "req_prev_jabatan": ["Head of Corporate Finance", "Head of Asset Allocation"]},
            {"nama": "Chief Technology Officer (CTO)", "gaji": 135000000, "live": 50000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Komputer", "Informatika", "AI"], "req_prev_jabatan": ["VP of Engineering Infrastructure", "VP of Cyber Security Security"]},
            {"nama": "Chief Legal Officer (CLO)", "gaji": 110000000, "live": 42000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Hukum"], "req_prev_jabatan": ["Head of Legal Litigations"]},
            {"nama": "Chief Data Officer (CDO)", "gaji": 140000000, "live": 55000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Data", "Analytics", "Kecerdasan"], "req_prev_jabatan": ["Director of Data Intelligence", "Principal Quantitative Strategist"]},
            {"nama": "Chief Operating Officer (COO)", "gaji": 125000000, "live": 48000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Manajemen", "Bisnis", "Logistik"], "req_prev_jabatan": ["Head of Global Supply Chain", "Director of Infrastructure Design"]},
            {"nama": "Managing Director of Hedge Fund", "gaji": 180000000, "live": 70000000, "tier": 4, "req_edu_level": 5, "req_jurusan_keywords": ["Kuantum", "Trading", "Arbitrage"], "req_prev_jabatan": ["Principal Quantitative Strategist", "Head of Asset Allocation"]},
            {"nama": "Chief HR Strategy Officer", "gaji": 95000000, "live": 38000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Psikologi", "Manajemen"], "req_prev_jabatan": ["Head of Human Capital Capital"]},
            {"nama": "VP Executive of Global Logistics", "gaji": 115000000, "live": 44000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Logistik", "Rantai Pasok"], "req_prev_jabatan": ["Head of Global Supply Chain"]},
            {"nama": "President Director of Engineering", "gaji": 130000000, "live": 49000000, "tier": 4, "req_edu_level": 4, "req_jurusan_keywords": ["Sipil", "Arsitektur", "Urban"], "req_prev_jabatan": ["Director of Infrastructure Design"]},
            {"nama": "Chief Strategy Officer (CSO)", "gaji": 145000000, "live": 52000000, "tier": 4, "req_edu_level": 5, "req_jurusan_keywords": ["Crises", "Strategic", "Venture"], "req_prev_jabatan": ["Principal Macro Economist", "Head of Venture Capital Incubation"]},

            # TIER 5: BOARD OF DIRECTORS / SUPREME BOARD CHAIR (Wajib dari Tier 4)
            {"nama": "CHIEF EXECUTIVE OFFICER (CEO)", "gaji": 350000000, "live": 110000000, "tier": 5, "req_edu_level": 5, "req_jurusan_keywords": ["Business", "Manajemen", "Strategic", "Economics"], "req_prev_jabatan": ["Chief Financial Officer (CFO)", "Chief Operating Officer (COO)", "Chief Technology Officer (CTO)"]},
            {"nama": "SUPREME BOARD GOVERNOR OF WALL STREET", "gaji": 500000000, "live": 150000000, "tier": 5, "req_edu_level": 5, "req_jurusan_keywords": ["Quantum", "Trading", "Financing", "Macro-Economy"], "req_prev_jabatan": ["Managing Director of Hedge Fund", "Chief Financial Officer (CFO)"]},
            {"nama": "GLOBAL EMPIRE CHAIRPERSON", "gaji": 750000000, "live": 200000000, "tier": 5, "req_edu_level": 5, "req_jurusan_keywords": ["Quantum", "Crises", "Sovereign", "Infrastructure"], "req_prev_jabatan": ["CHIEF EXECUTIVE OFFICER (CEO)", "SUPREME BOARD GOVERNOR OF WALL STREET"]}
        ]

        # AUTO EXPAND SISA JABATAN SINTETIS BERDASARKAN POLA HINGGA PAS GENAP AKURAT 80 PILIHAN PEKERJAAN
        bidang_list = ["Risk Dev", "Tax Tech", "AI Trade", "Cyber Legal", "Crypto Asset", "Bio Pharma", "Eco Quant", "Global Supply"]
        counter = 1
        while len(raw_jobs) < 80:
            b = random.choice(bidang_list)
            t = random.randint(1, 3)
            edu = t + 1
            raw_jobs.append({
                "nama": f"Specialist Ops {b} Level_{counter:02d}",
                "gaji": int(8000000 * t + random.randint(1000000, 5000000)),
                "live": int(3500000 * t),
                "tier": t,
                "req_edu_level": edu,
                "req_jurusan_keywords": [b.split()[0], b.split()[1], "Informatika", "Manajemen", "Sains"],
                "req_prev_jabatan": ["Junior Accountant Staff", "IT Support Engineer", "Data Entry Analyst"]
            })
            counter += 1
        return raw_jobs

    def acak_bursa_kerja_harian(self):
        # Update dinamis: Lowongan acak 8 pilihan berganti setiap siklus hari berakhir
        self.pekerjaan_hari_ini = random.sample(self.master_pekerjaan, min(len(self.master_pekerjaan), 8))

    def switch_screen(self, render_function):
        """
        Mengembalikan animasi asli bawaan game: Transisi tirai Frame horizontal
        yang bergeser masuk dan keluar secara konsisten dan stabil.
        """
        # Pengaman agar tidak terjadi klik ganda saat tirai sedang bergerak
        if hasattr(self, "transisi_sedang_berjalan") and self.transisi_sedang_berjalan:
            return
        self.transisi_sedang_berjalan = True

        lebar = self.main_container.winfo_width()
        if lebar <= 0: lebar = 950
        
        # Mengembalikan warna asli bawaan code (#0284c7)
        tirai = tk.Frame(self.main_container, bg="#0284c7", name="tirai")
        tirai.place(x=lebar, y=0, width=lebar, height=900)
        
        def geser_masuk(x):
            if x > 0:
                x -= 40
                tirai.place(x=x, y=0)
                self.root.after(10, lambda: geser_masuk(x))
            else:
                tirai.place(x=0, y=0)
                
                # Mengambil semua widget lama sebelum dihapus
                widget_lama = self.main_container.winfo_children()
                
                # Render halaman baru di background
                try:
                    render_function()
                except Exception as e:
                    print(f"Gagal memuat halaman: {e}")
                
                # Pastikan tirai tetap di atas widget baru saat geser keluar
                tirai.lift()
                
                # Hapus widget lama agar tidak menumpuk/menyatu
                for w in widget_lama:
                    if w != tirai:
                        try:
                            w.destroy()
                        except:
                            pass
                            
                geser_keluar(0)

        def geser_keluar(x):
            if x > -lebar:
                x -= 40
                tirai.place(x=x, y=0)
                self.root.after(10, lambda: geser_keluar(x))
            else:
                # Hancurkan tirai setelah keluar layar dan buka kunci tombol
                tirai.destroy()
                self.transisi_sedang_berjalan = False

        # Jalankan animasi asli
        geser_masuk(lebar)

    def animate_number_ticker(self, label, awal, akhir, prefix=""):
        def step(c, val):
            try:
                if c < 10:
                    val += (akhir - awal) / 10
                    label.config(text=f"{prefix}Rp {int(val):,}")
                    self.root.after(12, lambda: step(c+1, val))
                else: label.config(text=f"{prefix}Rp {int(akhir):,}")
            except tk.TclError: pass
        step(0, awal)

    def hitung_net_worth(self):
        v_ast = sum(self.portofolio[a] * self.harga_aset[a] for a in self.portofolio)
        v_re = sum(self.real_estate_milik[re] * self.daftar_real_estate[re]["harga"] for re in self.real_estate_milik)
        v_ob = sum(v["jumlah"] * v["harga"] for v in self.obligasi_aktif.values())
        return self.dana_tunai + v_ast + self.bank_deposit + v_re + v_ob + self.p2p_pendanaan - self.bank_pinjaman

    def hitung_total_passive_income_re(self):
        return sum(self.real_estate_milik[re] * self.daftar_real_estate[re]["income"] for re in self.real_estate_milik)

    def generate_massive_daily_news(self):
        self.berita_hari_ini = [
            f"📊 MARKET REPORT ➔ Bursa Karer diperbarui dengan lowongan posisi baru berdasarkan kualifikasi Gelar.",
            f"🔥 INTEL NEWS ➔ Pastikan kamu mengambil jenjang prasyarat jabatan berjenjang untuk melamar ke Direksi Tier tinggi."
        ]

    def render_sidebar(self):
        for w in self.sidebar_frame.winfo_children(): w.destroy()
        tk.Label(self.sidebar_frame, text="⚡ CORE TERMINAL v7.0", font=("Segoe UI", 12, "bold"), fg="#38bdf8", bg="#0b111e").pack(pady=20)
        
        current_date = self.tanggal_awal + timedelta(days=self.hari - 1)
        pw = tk.Frame(self.sidebar_frame, bg="#162238", padx=12, pady=12, highlightbackground="#233554", highlightthickness=1)
        pw.pack(fill="x", padx=12, pady=5)
        tk.Label(pw, text=f"📅 {current_date.strftime('%d %b %Y')}", font=("Segoe UI", 10, "bold"), fg="#fbbf24", bg="#162238").pack(anchor="w")
        tk.Label(pw, text=f"⏳ Hari Ke-{self.hari} / {self.total_hari}", font=("Segoe UI", 8), fg="#94a3b8", bg="#162238").pack(anchor="w", pady=3)
        tk.Label(pw, text=f"👤 Umur: {self.umur} Thn", font=("Segoe UI", 8), fg="#e2e8f0", bg="#162238").pack(anchor="w")

        pk = tk.Frame(self.sidebar_frame, bg="#0f172a", padx=12, pady=10, highlightbackground="#1e293b", highlightthickness=1)
        pk.pack(fill="x", padx=12, pady=5)
        tk.Label(pk, text=f"💼 Aktif: {self.pekerjaan_aktif['nama']}", font=("Segoe UI", 9, "bold"), fg="#e2e8f0", bg="#0f172a").pack(anchor="w")
        tk.Label(pk, text=f"🎓 {self.jurusan_aktif}", font=("Segoe UI", 8, "italic"), fg="#38bdf8", bg="#0f172a").pack(anchor="w", pady=4)
        tk.Label(pk, text=f"✨ Keahlian: {self.xp} XP", font=("Segoe UI", 8, "bold"), fg="#c084fc", bg="#0f172a").pack(anchor="w")

    def buka_lobby_screen(self):
        self.render_sidebar()
        self.gaji_harian = int(self.pekerjaan_aktif["gaji"] / 30)
        self.biaya_harian = int(self.pekerjaan_aktif["live"] / 30)
        nw = self.hitung_net_worth()

        f_macro = tk.Frame(self.main_container, bg="#0f172a", height=32, highlightbackground="#1e293b", highlightthickness=1)
        f_macro.pack(fill="x", padx=25, pady=(15,5))
        tk.Label(f_macro, text=f"📊 MARKET SENTIMENT: {self.market_sentiment}%", font=("Consolas", 9, "bold"), fg="#10b981", bg="#0f172a").pack(side="left", padx=15)
        tk.Label(f_macro, text=f"📈 INFLASI INTRADAY: {self.inflasi_rate}%", font=("Consolas", 9, "bold"), fg="#fbbf24", bg="#0f172a").pack(side="left", padx=20)

        f_tick = tk.Frame(self.main_container, bg="#060b13")
        f_tick.pack(fill="x", padx=25, pady=5)
        
        c_cs = tk.Frame(f_tick, bg="#091322", highlightbackground="#0284c7", highlightthickness=1, padx=15, pady=10)
        c_cs.pack(side="left", fill="both", expand=True, padx=(0,5))
        tk.Label(c_cs, text="LIQUID CASH (DANA TUNAI KAS)", font=("Segoe UI", 8, "bold"), fg="#38bdf8", bg="#091322").pack(anchor="w")
        lbl_c = tk.Label(c_cs, text="Rp 0", font=("Consolas", 15, "bold"), fg="#34d399", bg="#091322")
        lbl_c.pack(anchor="w")
        self.animate_number_ticker(lbl_c, self.prev_dana_tunai, self.dana_tunai)

        c_nw = tk.Frame(f_tick, bg="#110d24", highlightbackground="#7c3aed", highlightthickness=1, padx=15, pady=10)
        c_nw.pack(side="right", fill="both", expand=True, padx=(5,0))
        tk.Label(c_nw, text="NET WORTH VALUASI PORTOLIO", font=("Segoe UI", 8, "bold"), fg="#a78bfa", bg="#110d24").pack(anchor="w")
        lbl_n = tk.Label(c_nw, text="Rp 0", font=("Consolas", 15, "bold"), fg="#fbbf24", bg="#110d24")
        lbl_n.pack(anchor="w")
        self.animate_number_ticker(lbl_n, self.prev_net_worth, nw)

        self.prev_dana_tunai, self.prev_net_worth = self.dana_tunai, nw

        f_news = tk.LabelFrame(self.main_container, text=" 📡 SYSTEM INTELLIGENCE NEWS FEED ", font=("Segoe UI", 9, "bold"), fg="#fbbf24", bg="#080f1e", padx=12, pady=8)
        f_news.pack(fill="x", padx=25, pady=8)
        txt = tk.Text(f_news, bg="#080f1e", fg="#e2e8f0", font=("Consolas", 9), height=3, wrap="word", bd=0, highlightthickness=0)
        txt.pack(fill="x")
        for a in self.berita_hari_ini: txt.insert("end", f" ➔ {a}\n")
        txt.config(state="disabled")

        f_menu = tk.LabelFrame(self.main_container, text=" INTERACTIVE INTERFACE TERMINAL ", font=("Segoe UI", 9, "bold"), fg="#64748b", bg="#060b13", padx=10, pady=10)
        f_menu.pack(fill="both", expand=True, padx=25, pady=5)

        opt = {"font": ("Segoe UI", 10, "bold"), "width": 25, "bd": 0, "pady": 14, "cursor": "hand2"}
        tk.Button(f_menu, text="Aset Investasi", bg="#0284c7", fg="#ffffff", command=lambda: self.switch_screen(self.buka_trading_screen), **opt).grid(row=0, column=0, padx=12, pady=12)
        tk.Button(f_menu, text="Perbankan & Obligasi", bg="#059669", fg="#ffffff", command=lambda: self.switch_screen(self.buka_bank_screen), **opt).grid(row=0, column=1, padx=12, pady=12)
        tk.Button(f_menu, text="Bursa Karier", bg="#6d28d9", fg="#ffffff", command=lambda: self.switch_screen(self.buka_karir_screen), **opt).grid(row=0, column=2, padx=12, pady=12)
        tk.Button(f_menu, text="Real Estate", bg="#b45309", fg="#ffffff", command=lambda: self.switch_screen(self.buka_real_estate_screen), **opt).grid(row=1, column=0, padx=12, pady=12)
        tk.Button(f_menu, text="Akademik Edukasi", bg="#db2777", fg="#ffffff", command=lambda: self.switch_screen(self.buka_edukasi_screen), **opt).grid(row=1, column=1, padx=12, pady=12)
        tk.Button(f_menu, text="Aliansi Relasi", bg="#475569", fg="#ffffff", command=lambda: self.switch_screen(self.buka_relasi_screen), **opt).grid(row=1, column=2, padx=12, pady=12)

        tk.Button(self.main_container, text="⏩ AKHIRI SIKLUS HARI (REKALKULASI PASAR & KARIR)", width=52, pady=12, bg="#ea580c", fg="#ffffff", font=("Segoe UI", 10, "bold"), bd=0, command=self.proses_ganti_hari).pack(pady=15)

    # --- SCREEN TRADING & BANK ---
    def buka_trading_screen(self):
        tk.Label(self.main_container, text="📊 GLOBAL TRADING TERMINAL", font=("Segoe UI", 12, "bold"), fg="#0284c7", bg="#060b13").pack(pady=10)
        tk.Button(self.main_container, text="⬅️ KEMBALI KE LOBBY", bg="#475569", fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, padx=12, pady=4, command=lambda: self.switch_screen(self.buka_lobby_screen)).pack()
        f_box = tk.Frame(self.main_container, bg="#060b13")
        f_box.pack(fill="both", expand=True, padx=20, pady=10)
        cv = tk.Canvas(f_box, bg="#060b13", highlightthickness=0)
        sb = tk.Scrollbar(f_box, orient="vertical", command=cv.yview)
        sf = tk.Frame(cv, bg="#060b13")
        sf.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        cv.create_window((0,0), window=sf, anchor="nw", width=910)
        cv.configure(yscrollcommand=sb.set)
        cv.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        for idx, (n, p) in enumerate(list(self.harga_aset.items())):
            r, c = idx // 4, idx % 4
            bx = tk.Frame(sf, bg="#0f172a", highlightbackground="#1e293b", highlightthickness=1, padx=6, pady=6)
            bx.grid(row=r, column=c, padx=5, pady=5, sticky="ew")
            tk.Label(bx, text=f"💎 {n}", font=("Consolas", 10, "bold"), fg="#ffffff", bg="#0f172a").pack(anchor="w")
            tk.Label(bx, text=f"Rp {p:,}", font=("Consolas", 9), fg="#fbbf24", bg="#0f172a").pack(anchor="w")
            tk.Label(bx, text=f"Lot: {self.portofolio[n]}", font=("Segoe UI", 8), fg="#94a3b8", bg="#0f172a").pack(anchor="w")

        ft = tk.Frame(self.main_container, bg="#162238", padx=15, pady=10)
        ft.pack(fill="x", padx=20, pady=10)
        tk.Label(ft, text="Kode:", fg="#ffffff", bg="#162238").grid(row=0, column=0)
        self.entry_manual_aset = tk.Entry(ft, width=12)
        self.entry_manual_aset.grid(row=0, column=1, padx=5)
        self.entry_manual_aset.insert(0, "AAPL")
        tk.Label(ft, text="Vol:", fg="#ffffff", bg="#162238").grid(row=0, column=2)
        self.entry_jumlah = tk.Entry(ft, width=8)
        self.entry_jumlah.grid(row=0, column=3, padx=5)
        self.entry_jumlah.insert(0, "1")
        tk.Button(ft, text="🟢 BELI", bg="#10b981", fg="#ffffff", command=lambda: self.eksekusi_trading("BELI")).grid(row=0, column=4, padx=5)
        tk.Button(ft, text="🔴 JUAL", bg="#ef4444", fg="#ffffff", command=lambda: self.eksekusi_trading("JUAL")).grid(row=0, column=5, padx=5)

    def eksekusi_trading(self, j):
        a = self.entry_manual_aset.get().upper().strip()
        if a not in self.harga_aset: return
        try: q = int(self.entry_jumlah.get())
        except: return
        tot = q * self.harga_aset[a]
        if j == "BELI" and self.dana_tunai >= tot: self.dana_tunai -= tot; self.portofolio[a] += q
        elif j == "JUAL" and self.portofolio[a] >= q: self.dana_tunai += tot; self.portofolio[a] -= q
        self.switch_screen(self.buka_trading_screen)

    def buka_bank_screen(self):
        tk.Label(self.main_container, text="🏦 PERBANKAN & MUTASI MODAL", font=("Segoe UI", 12, "bold"), fg="#059669", bg="#060b13").pack(pady=10)
        tk.Button(self.main_container, text="⬅️ LOBBY", bg="#475569", fg="#ffffff", command=lambda: self.switch_screen(self.buka_lobby_screen)).pack()
        f = tk.Frame(self.main_container, bg="#060b13", padx=30, pady=20)
        f.pack(fill="both")
        
        fb = tk.LabelFrame(f, text=" Rekening Bank ", fg="#34d399", bg="#0f172a", padx=10, pady=10)
        fb.pack(fill="x", pady=5)
        tk.Label(fb, text=f"Tabungan: Rp {self.bank_deposit:,.0f} | Pinjaman: Rp {self.bank_pinjaman:,.0f}", bg="#0f172a", fg="#ffffff").pack()
        self.eb = tk.Entry(fb); self.eb.pack(pady=5); self.eb.insert(0, "5000000")
        
        fbtn = tk.Frame(fb, bg="#0f172a")
        fbtn.pack()
        tk.Button(fbtn, text="Setor", bg="#059669", fg="#ffffff", command=lambda: self.mutasi("SETOR")).grid(row=0, column=0, padx=2)
        tk.Button(fbtn, text="Tarik", bg="#475569", fg="#ffffff", command=lambda: self.mutasi("TARIK")).grid(row=0, column=1, padx=2)
        tk.Button(fbtn, text="Pinjam", bg="#b45309", fg="#ffffff", command=lambda: self.mutasi("PINJAM")).grid(row=0, column=2, padx=2)
        tk.Button(fbtn, text="Bayar", bg="#be123c", fg="#ffffff", command=lambda: self.mutasi("BAYAR")).grid(row=0, column=3, padx=2)

        fo = tk.LabelFrame(f, text=" SBN & Obligasi Korporasi ", fg="#fbbf24", bg="#0f172a", padx=10, pady=10)
        fo.pack(fill="x", pady=10)
        for name, ob in self.obligasi_aktif.items():
            tk.Label(fo, text=f"📜 {name} - Rp {ob['harga']:,} | Milik: {ob['jumlah']} Lembar", bg="#0f172a", fg="#f1f5f9").pack(anchor="w")
            tk.Button(fo, text="Beli 1 Lembar", bg="#fbbf24", fg="#0f172a", command=lambda n=name: self.beli_ob(n)).pack(anchor="e")

    def mutasi(self, t):
        try: v = float(self.eb.get())
        except: return
        if t == "SETOR" and self.dana_tunai >= v: self.dana_tunai -= v; self.bank_deposit += v
        elif t == "TARIK" and self.bank_deposit >= v: self.bank_deposit -= v; self.dana_tunai += v
        elif t == "PINJAM": self.bank_pinjaman += v; self.dana_tunai += v
        elif t == "BAYAR" and self.dana_tunai >= v: self.dana_tunai -= min(v, self.bank_pinjaman); self.bank_pinjaman -= min(v, self.bank_pinjaman)
        self.switch_screen(self.buka_bank_screen)

    def beli_ob(self, n):
        if self.dana_tunai >= self.obligasi_aktif[n]["harga"]:
            self.dana_tunai -= self.obligasi_aktif[n]["harga"]
            self.obligasi_aktif[n]["jumlah"] += 1
        self.switch_screen(self.buka_bank_screen)

    # --- OPTION AKADEMIK EDISI 5 PILAR & 40 JURUSAN ---
    def buka_edukasi_screen(self):
        tk.Label(self.main_container, text="🎓 PENGEMBANGAN AKADEMIK KUALIFIKASI", font=("Segoe UI", 12, "bold"), fg="#db2777", bg="#060b13").pack(pady=10)
        tk.Button(self.main_container, text="⬅️ KEMBALI", bg="#475569", fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, command=lambda: self.switch_screen(self.buka_lobby_screen)).pack(pady=5)

        fe = tk.Frame(self.main_container, bg="#0f172a", padx=15, pady=15)
        fe.pack(fill="both", expand=True, padx=25, pady=10)

        # Lewati indeks 0 (SMA) langsung tampilkan 5 Pilar Utama
        for idx in range(1, len(self.nama_edu)):
            pilar = self.nama_edu[idx]
            biaya = self.biaya_edu[idx]
            
            box = tk.Frame(fe, bg="#162238", highlightbackground="#233554", highlightthickness=1, pady=6)
            box.pack(fill="x", pady=4)
            
            tk.Label(box, text=f"⚡ PILAR: {pilar} | Uang Kuliah: Rp {biaya:,.0f}", font=("Segoe UI", 9, "bold"), fg="#ffffff", bg="#162238").pack(side="left", padx=15)
            
            if self.tingkat_edu >= idx:
                tk.Label(box, text="LULUS TERVERIFIKASI ✔️", fg="#34d399", bg="#162238", font=("Segoe UI", 8, "bold")).pack(side="right", padx=15)
            else:
                tk.Button(box, text="Buka 40 Jurusan", bg="#db2777", fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, padx=10, command=lambda i=idx, b=biaya, p=pilar: self.buka_cabang_jurusan(i, b, p)).pack(side="right", padx=15)

    def buka_cabang_jurusan(self, target_idx, biaya, pilar_nama):
        for w in self.main_container.winfo_children():
            if w.winfo_name() != "tirai": w.destroy()

        tk.Label(self.main_container, text=f"🧬 DAFTAR 40 JURUSAN TINGKAT {pilar_nama.upper()}", font=("Segoe UI", 11, "bold"), fg="#fbbf24", bg="#060b13").pack(pady=10)
        tk.Button(self.main_container, text="⬅️ KEMBALI KURSUS PILAR", bg="#475569", fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, command=lambda: self.switch_screen(self.buka_edukasi_screen)).pack(pady=5)

        f_scroll_box = tk.Frame(self.main_container, bg="#060b13")
        f_scroll_box.pack(fill="both", expand=True, padx=20, pady=10)
        
        cv = tk.Canvas(f_scroll_box, bg="#060b13", highlightthickness=0)
        sb = tk.Scrollbar(f_scroll_box, orient="vertical", command=cv.yview)
        sf = tk.Frame(cv, bg="#060b13")
        sf.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        cv.create_window((0,0), window=sf, anchor="nw", width=880)
        cv.configure(yscrollcommand=sb.set)
        cv.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        daftar_jurusan = self.database_jurusan[pilar_nama]
        for j_nama in daftar_jurusan:
            jf = tk.Frame(sf, bg="#111827", highlightbackground="#1f2937", highlightthickness=1)
            jf.pack(fill="x", pady=2, padx=10)
            
            tk.Label(jf, text=f"🎓 {j_nama}", font=("Consolas", 9), fg="#e2e8f0", bg="#111827").pack(side="left", padx=10, pady=4)
            tk.Button(jf, text="Ambil Pendidikan & Ujian", bg="#10b981", fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, command=lambda t=target_idx, b=biaya, j=j_nama: self.eksekusi_kuliah(t, b, j)).pack(side="right", padx=10)

    def eksekusi_kuliah(self, target_idx, biaya, nama_lengkap_jurusan):
        if self.dana_tunai < biaya:
            messagebox.showerror("Gagal", "Alokasi likuiditas kas tidak cukup untuk membayar biaya kuliah!"); return
        if target_idx != self.tingkat_edu + 1:
            messagebox.showerror("Gagal", "Kamu harus menyelesaikan pilar jenjang pendidikan di bawahnya terlebih dahulu!"); return
        
        self.dana_tunai -= biaya
        self.tingkat_edu = target_idx
        self.jurusan_aktif = nama_lengkap_jurusan
        messagebox.showinfo("Lulus", f"Selamat! Anda lulus dengan kualifikasi gelar resmi:\n{nama_lengkap_jurusan}")
        self.switch_screen(self.buka_edukasi_screen)

    # --- OPTION BURSA KARIR (JABATAN BERGANTI & SYARAT DUAL PREREQUISITE) ---
    def buka_karir_screen(self):
        tk.Label(self.main_container, text="💼 CORPORATE REKRUTMEN TERMINAL (DYNAMIC CYCLES)", font=("Segoe UI", 12, "bold"), fg="#7c3aed", bg="#060b13").pack(pady=10)
        tk.Button(self.main_container, text="⬅️ LOBBY TERMINAL", bg="#475569", fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, command=lambda: self.switch_screen(self.buka_lobby_screen)).pack(pady=4)
        
        tk.Label(self.main_container, text="※ Daftar lowongan di bawah ini dapat berubah/update secara otomatis setiap hari.", font=("Segoe UI", 8, "italic"), fg="#94a3b8", bg="#060b13").pack()

        f_cont = tk.Frame(self.main_container, bg="#060b13")
        f_cont.pack(fill="both", expand=True, padx=20, pady=5)
        
        cv = tk.Canvas(f_cont, bg="#060b13", highlightthickness=0)
        sb = tk.Scrollbar(f_cont, orient="vertical", command=cv.yview)
        sf = tk.Frame(cv, bg="#060b13")
        sf.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        cv.create_window((0,0), window=sf, anchor="nw", width=860)
        cv.configure(yscrollcommand=sb.set)
        cv.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        for job in self.pekerjaan_hari_ini:
            jf = tk.Frame(sf, bg="#162238", highlightbackground="#233554", highlightthickness=1)
            jf.pack(fill="x", pady=4, padx=5)
            
            # Parsing teks prasyarat ganda (Gelar/Jurusan + Jabatan)
            gelar_nama = self.nama_edu[job["req_edu_level"]]
            keywords = ", ".join(job["req_jurusan_keywords"])
            syarat_jabatan = ", ".join(job["req_prev_jabatan"]) if job["req_prev_jabatan"] else "Tanpa Syarat Jabatan (Entry Level)"
            
            desc = f"💼 {job['nama']} [Tier {job['tier']}]\n" \
                   f"💰 Gaji: Rp {job['gaji']:,}/Bulan | Biaya Hidup: Rp {job['live']:,}/Bulan\n" \
                   f"🎓 Prasyarat Akademik: Gelar Minimal {gelar_nama} (Rumpun: {keywords})\n" \
                   f"⛓️ Prasyarat Karir Jabatan: Wajib Pernah menjabat sebagai: {syarat_jabatan}"
            
            tk.Label(jf, text=desc, font=("Segoe UI", 8), fg="#f8fafc", bg="#162238", justify="left").pack(side="left", padx=10, pady=5)
            
            if self.pekerjaan_aktif["nama"] == job["nama"]:
                tk.Label(jf, text="PEKERJAAN AKTIF ✔️", fg="#34d399", bg="#162238", font=("Segoe UI", 8, "bold")).pack(side="right", padx=15)
            else:
                tk.Button(jf, text="Ajukan Lamaran", bg="#7c3aed", fg="#ffffff", font=("Segoe UI", 8, "bold"), command=lambda j=job: self.eksekusi_lamar_kerja(j)).pack(side="right", padx=15)

    def eksekusi_lamar_kerja(self, job):
        # 1. Validasi Tingkat Gelar Akademik
        if self.tingkat_edu < job["req_edu_level"]:
            messagebox.showerror("Ditolak HRD", f"Lamaran ditolak! Posisi ini mewajibkan kualifikasi minimal lulusan {self.nama_edu[job['req_edu_level']]}!"); return
        
        # 2. Validasi Kesesuaian Rumpun Jurusan Aktif Pemain
        match_jurusan = False
        if job["req_edu_level"] == 0: match_jurusan = True # Lulusan sekolah umum bebas keyword
        else:
            for key in job["req_jurusan_keywords"]:
                if key.lower() in self.jurusan_aktif.lower(): match_jurusan = True; break
        
        if not match_jurusan:
            messagebox.showerror("Ditolak HRD", f"Lamaran ditolak! Jurusan Anda ({self.jurusan_aktif}) tidak cocok dengan kompetensi rumpun bidang lowongan ini."); return

        # 3. Validasi Prasyarat Ganda Jabatan Sebelumnya (Manajer -> Direktur dll)
        if job["req_prev_jabatan"]:
            if self.pekerjaan_aktif["nama"] not in job["req_prev_jabatan"]:
                syarat_teks = " atau ".join(job["req_prev_jabatan"])
                messagebox.showerror("Ditolak HRD", f"Lamaran ditolak! Anda tidak memenuhi kenaikan karier berjenjang. Untuk menduduki posisi ini, jabatan aktif Anda saat ini harus berupa: {syarat_teks}"); return

        # Sukses lolos interview rekrutmen ganda
        self.pekerjaan_aktif = job
        messagebox.showinfo("Diterima", f"Selamat! Anda berhasil lolos seleksi ketat dan kini menjabat sebagai {job['nama']}.")
        self.switch_screen(self.buka_lobby_screen)

    # --- OPTION REAL ESTATE ---
    def buka_real_estate_screen(self):
        tk.Label(self.main_container, text="🏢 ACQUISITION REAL ESTATE HUB", font=("Segoe UI", 12, "bold"), fg="#b45309", bg="#060b13").pack(pady=10)
        tk.Button(self.main_container, text="⬅️ LOBBY", bg="#475569", fg="#ffffff", command=lambda: self.switch_screen(self.buka_lobby_screen)).pack()
        f_cont = tk.Frame(self.main_container, bg="#060b13")
        f_cont.pack(fill="both", expand=True, padx=25, pady=5)
        cv = tk.Canvas(f_cont, bg="#060b13", highlightthickness=0)
        sb = tk.Scrollbar(f_cont, orient="vertical", command=cv.yview)
        sf = tk.Frame(cv, bg="#060b13")
        sf.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        cv.create_window((0,0), window=sf, anchor="nw", width=850)
        cv.configure(yscrollcommand=sb.set)
        cv.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        for n, p in self.daftar_real_estate.items():
            fr = tk.Frame(sf, bg="#162238", highlightbackground="#233554", highlightthickness=1)
            fr.pack(fill="x", pady=4, padx=5)
            inf = f"🏢 {n}\nHarga: Rp {p['harga']:,.0f} | Pendapatan Pasif: +Rp {p['income']:,.0f}/Hari\nJumlah Kepemilikan: {self.real_estate_milik[n]} Unit"
            tk.Label(fr, text=inf, font=("Segoe UI", 9), fg="#f8fafc", bg="#162238", justify="left").pack(side="left", padx=15)
            tk.Button(fr, text="Beli Properti", bg="#b45309", fg="#ffffff", command=lambda nm=n: self.beli_re(nm)).pack(side="right", padx=15)

    def beli_re(self, n):
        if self.dana_tunai >= self.daftar_real_estate[n]["harga"]:
            self.dana_tunai -= self.daftar_real_estate[n]["harga"]
            self.real_estate_milik[n] += 1
        self.switch_screen(self.buka_real_estate_screen)

    # --- OPTION ALIANSI RELASI (30 INTEGRASI RELASI & GRATIS AWAL) ---
    def buka_relasi_screen(self):
        tk.Label(self.main_container, text="🤝 JARINGAN RELASI ELITE & STRATEGIC ALLIANCE (30 NETWORKS)", font=("Segoe UI", 12, "bold"), fg="#475569", bg="#060b13").pack(pady=10)
        tk.Button(self.main_container, text="⬅️ KEMBALI KE LOBBY", bg="#475569", fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, command=lambda: self.switch_screen(self.buka_lobby_screen)).pack(pady=5)

        f_container = tk.Frame(self.main_container, bg="#060b13")
        f_container.pack(fill="both", expand=True, padx=25, pady=10)
        
        cv = tk.Canvas(f_container, bg="#060b13", highlightthickness=0)
        sb = tk.Scrollbar(f_container, orient="vertical", command=cv.yview)
        sf = tk.Frame(cv, bg="#060b13")
        sf.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        cv.create_window((0,0), window=sf, anchor="nw", width=850)
        cv.configure(yscrollcommand=sb.set)
        cv.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        for nama, data in self.relasi.items():
            rf = tk.Frame(sf, bg="#162238", highlightbackground="#233554", highlightthickness=1)
            rf.pack(fill="x", pady=5, padx=5, ipady=4)
            
            layak = self.cek_kelayakan_relasi(data)
            
            if data["tipe_syarat"] == "gratis":
                warna_syarat = "#60a5fa"
                status_teks = " [TERBUKA OTOMATIS]"
            else:
                warna_syarat = "#34d399" if layak else "#f87171"
                status_teks = " [DIIZINKAN LOBI]" if layak else " [TERKUNCI SYARAT]"

            desc = f"👤 {nama}\nPoin Aliansi: {data['poin']} | Efek Perk: {data['perk']}"
            tk.Label(rf, text=desc, font=("Segoe UI", 9), fg="#f8fafc", bg="#162238", justify="left").pack(side="left", padx=15)
            tk.Label(rf, text=f"{data['syarat_teks']}{status_teks}", font=("Segoe UI", 8, "italic"), fg=warna_syarat, bg="#162238").pack(side="left", padx=15)
            
            # Eksekusi biaya lobi perjamuan gala dinner dinner elite
            btn_state = tk.NORMAL if layak else tk.DISABLED
            btn_color = "#3b82f6" if data["tipe_syarat"] == "gratis" else ("#475569" if layak else "#1e293b")
            
            tk.Button(rf, text="Lobi Perjamuan (Rp 5 Juta)", bg=btn_color, fg="#ffffff", font=("Segoe UI", 8, "bold"), bd=0, state=btn_state, command=lambda n=nama: self.eksekusi_lobi_relasi(n)).pack(side="right", padx=15)

    def cek_kelayakan_relasi(self, data):
        t = data["tipe_syarat"]
        v = data["min_val"]
        if t == "gratis": return True
        if t == "edu": return self.tingkat_edu >= v
        if t == "xp": return self.xp >= v
        if t == "cash": return self.dana_tunai >= v
        if t == "properti": return sum(self.real_estate_milik.values()) >= v
        if t == "depo": return self.bank_deposit >= v
        if t == "nw": return self.hitung_net_worth() >= v
        if t == "luhut": return self.hitung_net_worth() >= v and self.tingkat_edu >= 3
        if t == "has_asset": return any(v in k for k in self.portofolio if self.portofolio[k] > 0)
        if t == "has_re": return self.real_estate_milik.get(v, 0) > 0
        if t == "has_ob": return self.obligasi_aktif[v]["jumlah"] > 0
        return True

    def eksekusi_lobi_relasi(self, nama):
        if self.dana_tunai < 5000000:
            messagebox.showerror("Gagal", "Dana kas operasional tidak mencukupi membiayai perjamuan elite!"); return
        self.dana_tunai -= 5000000
        self.relasi[nama]["poin"] += 20
        messagebox.showinfo("Sukses", f"Berhasil memperkuat ikatan aliansi dengan {nama}! Poin naik +20.")
        self.switch_screen(self.buka_relasi_screen)

    # --- REKALKULASI PERGANTIAN BULAN/HARI HARIAN ---
    def proses_ganti_hari(self):
        p_re = self.hitung_total_passive_income_re()
        p_ob = sum(v["jumlah"] * v["bunga_harian"] for v in self.obligasi_aktif.values())
        p_p2p = self.p2p_pendanaan * self.p2p_rate_harian

        # Tambahan bonus pasif dari relasi gratis (Ibu Kandung)
        if self.relasi["Ibu Kandung Tercinta"]["poin"] > 0:
            self.xp += 3

        self.dana_tunai += (self.gaji_harian - self.biaya_harian + p_re + p_ob + p_p2p)
        self.xp += 2 

        # Fluktuasi Pasar Saham Makro & Finansial
        self.market_sentiment = max(10, min(100, self.market_sentiment + random.randint(-15, 15)))
        self.inflasi_rate = round(max(1.0, min(15.0, self.inflasi_rate + random.uniform(-0.8, 1.2))), 1)

        self.bank_deposit *= (1.0 + (self.bunga_deposit_tahunan / 360.0))
        self.bank_pinjaman *= (1.0 + (self.bunga_pinjaman_tahunan / 360.0))
        
        for asset in self.harga_aset:
            f = random.uniform(-0.12, 0.12)
            if self.market_sentiment > 70: f += 0.02
            self.harga_aset[asset] = max(10, int(self.harga_aset[asset] * (1.0 + f)))
        
        # UPDATE DINAMIS SISTEM BURSA KERJA TIAP HARI BERGANTI
        self.acak_bursa_kerja_harian()
        
        self.hari += 1
        if self.hari > self.total_hari:
            final_nw = self.hitung_net_worth()
            messagebox.showinfo("FINISH", f"Siklus finansial 31 hari selesai!\nValuasi Kerajaan Finansial Anda (Net Worth): Rp {final_nw:,.0f}")
            self.root.destroy(); return
            
        self.generate_massive_daily_news()
        self.switch_screen(self.buka_lobby_screen)

if __name__ == "__main__":
    app_root = tk.Tk()
    game_engine = WallStreetTycoonApp(app_root)
    app_root.mainloop()