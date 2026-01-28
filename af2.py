class KalkulatorUangSaku:
    """
    Aplikasi Kalkulator Uang Saku Anak Sekolah SMA
    Membantu mengelola dan menghitung uang saku sehari-hari
    """
    """Atribut kelas untuk menyimpan data aplikasi"""
    def __init__(self):
        self.nama = ""
        self.uang_saku_harian = 0
        self.transaksi = []
        self.saldo = 0
        
    def bersihkan_layar(self):
        """Membersihkan layar terminal"""
        print("\n" * 50)
    
    def tampilkan_banner(self):
        """Menampilkan banner aplikasi"""
        print("=" * 50)
        print("   KALKULATOR UANG SAKU ANAK SEKOLAH SMA")
        print("=" * 50)
    
    def tampilkan_menu_utama(self):
        """Menampilkan menu utama aplikasi"""
        print("\n" + "=" * 50)
        print("MENU UTAMA")
        print("=" * 50)
        print("1. Setup Profil (Nama dan Uang Saku Harian)")
        print("2. Lihat Profil")
        print("3. Catat Pengeluaran")
        print("4. Catat Pemasukan")
        print("5. Lihat Riwayat Transaksi")
        print("6. Lihat Ringkasan Saldo")
        print("7. Analisis Pengeluaran")
        print("8. Reset Data")
        print("9. Keluar")
        print("=" * 50)
    
    def setup_profil(self):
        """Setup profil nama dan uang saku harian"""
        print("\n--- SETUP PROFIL ---")
        try:
            nama = input("Masukkan nama Anda: ").strip()
            if not nama:
                print("Nama tidak boleh kosong!")
                return
            
            self.nama = nama
            
            uang_saku = float(input("Masukkan uang saku harian (Rp): "))
            if uang_saku < 0:
                print("Uang saku tidak boleh negatif!")
                return
            
            self.uang_saku_harian = uang_saku
            self.saldo = uang_saku
            self.transaksi = []
            
            print(f"\nProf ilbaru berhasil disimpan!")
            print(f"Nama: {self.nama}")
            print(f"Uang Saku Harian: Rp {self.uang_saku_harian:,.0f}")
        except ValueError:
            print("Input tidak valid! Masukkan angka untuk uang saku.")
    
    def lihat_profil(self):
        """Menampilkan profil pengguna"""
        print("\n--- PROFIL PENGGUNA ---")
        if not self.nama:
            print("Profil belum disetup. Silakan setup profil terlebih dahulu.")
            return
        
        print(f"Nama: {self.nama}")
        print(f"Uang Saku Harian: Rp {self.uang_saku_harian:,.0f}")
        print(f"Saldo Saat Ini: Rp {self.saldo:,.0f}")
        print(f"Total Transaksi: {len(self.transaksi)}")
    
    def catat_pengeluaran(self):
        """Mencatat pengeluaran"""
        if not self.nama:
            print("\nProf ilbelum disetup. Silakan setup profil terlebih dahulu.")
            return
        
        print("\n--- CATAT PENGELUARAN ---")
        try:
            keterangan = input("Keterangan pengeluaran: ").strip()
            if not keterangan:
                print("Keterangan tidak boleh kosong!")
                return
            
            jumlah = float(input("Jumlah pengeluaran (Rp): "))
            if jumlah <= 0:
                print("Jumlah harus lebih dari 0!")
                return
            
            if jumlah > self.saldo:
                print(f"\nSaldo tidak cukup! Saldo Anda hanya Rp {self.saldo:,.0f}")
                return
            
            self.saldo -= jumlah
            self.transaksi.append({
                'tipe': 'PENGELUARAN',
                'keterangan': keterangan,
                'jumlah': jumlah,
                'saldo_setelah': self.saldo
            })
            
            print(f"\nPengeluaran berhasil dicatat!")
            print(f"Keterangan: {keterangan}")
            print(f"Jumlah: Rp {jumlah:,.0f}")
            print(f"Saldo tersisa: Rp {self.saldo:,.0f}")
        except ValueError:
            print("Input tidak valid! Masukkan angka untuk jumlah.")
    
    def catat_pemasukan(self):
        """Mencatat pemasukan tambahan"""
        if not self.nama:
            print("\nProf ilbelum disetup. Silakan setup profil terlebih dahulu.")
            return
        
        print("\n--- CATAT PEMASUKAN ---")
        try:
            keterangan = input("Keterangan pemasukan: ").strip()
            if not keterangan:
                print("Keterangan tidak boleh kosong!")
                return
            
            jumlah = float(input("Jumlah pemasukan (Rp): "))
            if jumlah <= 0:
                print("Jumlah harus lebih dari 0!")
                return
            
            self.saldo += jumlah
            self.transaksi.append({
                'tipe': 'PEMASUKAN',
                'keterangan': keterangan,
                'jumlah': jumlah,
                'saldo_setelah': self.saldo
            })
            
            print(f"\nPemasukan berhasil dicatat!")
            print(f"Keterangan: {keterangan}")
            print(f"Jumlah: Rp {jumlah:,.0f}")
            print(f"Saldo tersisa: Rp {self.saldo:,.0f}")
        except ValueError:
            print("Input tidak valid! Masukkan angka untuk jumlah.")
    
    def lihat_riwayat_transaksi(self):
        """Menampilkan riwayat transaksi"""
        if not self.nama:
            print("\nProf ilbelum disetup. Silakan setup profil terlebih dahulu.")
            return
        
        print("\n--- RIWAYAT TRANSAKSI ---")
        if not self.transaksi:
            print("Belum ada transaksi.")
            return
        
        print(f"\nTotal transaksi: {len(self.transaksi)}")
        print("-" * 70)
        print(f"{'No':<3} {'Tipe':<12} {'Keterangan':<20} {'Jumlah':<12} {'Saldo':<12}")
        print("-" * 70)
        
        for idx, trans in enumerate(self.transaksi, 1):
            print(f"{idx:<3} {trans['tipe']:<12} {trans['keterangan']:<20} "
                  f"Rp {trans['jumlah']:>10,.0f} Rp {trans['saldo_setelah']:>10,.0f}")
        
        print("-" * 70)
    
    def lihat_ringkasan_saldo(self):
        """Menampilkan ringkasan saldo"""
        if not self.nama:
            print("\nProf ilbelum disetup. Silakan setup profil terlebih dahulu.")
            return
        
        print("\n--- RINGKASAN SALDO ---")
        print(f"Nama: {self.nama}")
        print(f"Uang Saku Harian: Rp {self.uang_saku_harian:,.0f}")
        print(f"Saldo Saat Ini: Rp {self.saldo:,.0f}")
        
        # Hitung statistik
        total_pengeluaran = 0
        total_pemasukan = 0
        
        for trans in self.transaksi:
            if trans['tipe'] == 'PENGELUARAN':
                total_pengeluaran += trans['jumlah']
            else:
                total_pemasukan += trans['jumlah']
        
        print(f"\nStatistik Transaksi:")
        print(f"Total Pengeluaran: Rp {total_pengeluaran:,.0f}")
        print(f"Total Pemasukan: Rp {total_pemasukan:,.0f}")
        print(f"Selisih: Rp {total_pemasukan - total_pengeluaran:,.0f}")
        
        if self.saldo < self.uang_saku_harian:
            print(f"\n⚠ Saldo Anda kurang dari uang saku harian!")
            print(f"Kurang: Rp {self.uang_saku_harian - self.saldo:,.0f}")
        else:
            print(f"\n✓ Saldo Anda masih cukup!")
            print(f"Sisa: Rp {self.saldo - self.uang_saku_harian:,.0f}")
    
    def analisis_pengeluaran(self):
        """Menganalisis pengeluaran berdasarkan kategori"""
        if not self.nama:
            print("\nProf ilbelum disetup. Silakan setup profil terlebih dahulu.")
            return
        
        print("\n--- ANALISIS PENGELUARAN ---")
        
        pengeluaran_per_kategori = {}
        
        for trans in self.transaksi:
            if trans['tipe'] == 'PENGELUARAN':
                kategori = trans['keterangan']
                if kategori not in pengeluaran_per_kategori:
                    pengeluaran_per_kategori[kategori] = 0
                pengeluaran_per_kategori[kategori] += trans['jumlah']
        
        if not pengeluaran_per_kategori:
            print("Belum ada pengeluaran yang dicatat.")
            return
        
        total_pengeluaran = sum(pengeluaran_per_kategori.values())
        
        print(f"\nTotal Pengeluaran: Rp {total_pengeluaran:,.0f}\n")
        print("-" * 50)
        print(f"{'Kategori':<25} {'Jumlah':<15} {'Persentase':<10}")
        print("-" * 50)
        
        # Sort berdasarkan jumlah terbesar
        kategori_sorted = sorted(pengeluaran_per_kategori.items(), 
                                 key=lambda x: x[1], reverse=True)
        
        for kategori, jumlah in kategori_sorted:
            persentase = (jumlah / total_pengeluaran * 100) if total_pengeluaran > 0 else 0
            print(f"{kategori:<25} Rp {jumlah:>12,.0f} {persentase:>8.1f}%")
        
        print("-" * 50)
    
    def reset_data(self):
        """Reset semua data"""
        print("\n--- RESET DATA ---")
        konfirmasi = input("Apakah Anda yakin ingin menghapus semua data? (ya/tidak): ").strip().lower()
        
        if konfirmasi == 'ya':
            self.nama = ""
            self.uang_saku_harian = 0
            self.transaksi = []
            self.saldo = 0
            print("Data berhasil direset!")
        else:
            print("Reset dibatalkan.")
    
    def jalankan(self):
        """Menjalankan aplikasi"""
        while True:
            self.tampilkan_banner()
            self.tampilkan_menu_utama()
            
            pilihan = input("Pilih menu (1-9): ").strip()
            
            if pilihan == '1':
                self.setup_profil()
            elif pilihan == '2':
                self.lihat_profil()
            elif pilihan == '3':
                self.catat_pengeluaran()
            elif pilihan == '4':
                self.catat_pemasukan()
            elif pilihan == '5':
                self.lihat_riwayat_transaksi()
            elif pilihan == '6':
                self.lihat_ringkasan_saldo()
            elif pilihan == '7':
                self.analisis_pengeluaran()
            elif pilihan == '8':
                self.reset_data()
            elif pilihan == '9':
                print("\nTerima kasih telah menggunakan Kalkulator Uang Saku!")
                print("Sampai jumpa lagi!")
                break
            else:
                print("Menu tidak valid! Silakan pilih 1-9.")
            
            input("\nTekan Enter untuk melanjutkan...")

            def berikan_saran_keuangan(self):
                """Memberikan saran dan keterangan berdasarkan analisis pengeluaran dan pemasukan"""
                if not self.nama:
                    print("\nProfil belum disetup. Silakan setup profil terlebih dahulu.")
                    return
                
                print("\n--- SARAN KEUANGAN ---")
                
                if not self.transaksi:
                    print("Belum ada data transaksi untuk dianalisis.")
                    return
                
                # Hitung statistik
                total_pengeluaran = 0
                total_pemasukan = 0
                jumlah_pengeluaran = 0
                jumlah_pemasukan = 0
                
                for trans in self.transaksi:
                    if trans['tipe'] == 'PENGELUARAN':
                        total_pengeluaran += trans['jumlah']
                        jumlah_pengeluaran += 1
                    else:
                        total_pemasukan += trans['jumlah']
                        jumlah_pemasukan += 1
                
                # Rata-rata pengeluaran per transaksi
                rata_rata_pengeluaran = total_pengeluaran / jumlah_pengeluaran if jumlah_pengeluaran > 0 else 0
                
                print(f"\n📊 ANALISIS DATA KEUANGAN:")
                print(f"Total Pengeluaran: Rp {total_pengeluaran:,.0f}")
                print(f"Total Pemasukan: Rp {total_pemasukan:,.0f}")
                print(f"Saldo Akhir: Rp {self.saldo:,.0f}")
                print(f"Rata-rata Pengeluaran per Transaksi: Rp {rata_rata_pengeluaran:,.0f}")
                
                print(f"\n💡 SARAN & KETERANGAN:")
                
                # Saran berdasarkan kondisi saldo
                if self.saldo < 0:
                    print("⛔ KRITIS: Saldo Anda negatif! Segera cari sumber pemasukan.")
                elif self.saldo < self.uang_saku_harian * 0.25:
                    print("⚠️ BAHAYA: Saldo sangat rendah, kurang dari 25% uang saku harian.")
                    print("   Sebaiknya kurangi pengeluaran atau cari pemasukan tambahan.")
                elif self.saldo < self.uang_saku_harian * 0.5:
                    print("⚠️ HATI-HATI: Saldo sudah mencapai 50% dari uang saku harian.")
                    print("   Pertimbangkan untuk mengurangi pengeluaran.")
                else:
                    print("✅ BAIK: Saldo Anda masih sehat dan cukup untuk pengeluaran.")
                
                # Saran berdasarkan rasio pengeluaran
                if total_pengeluaran > 0:
                    rasio_hemat = (self.saldo / self.uang_saku_harian * 100) if self.uang_saku_harian > 0 else 0
                    
                    if rasio_hemat > 80:
                        print("💰 SANGAT BAGUS: Anda sangat hemat! Pertahankan kebiasaan ini.")
                    elif rasio_hemat > 50:
                        print("👍 BAIK: Pengeluaran Anda terkontrol dengan baik.")
                    elif rasio_hemat > 20:
                        print("⚠️ CUKUP: Mulai perhatikan pengeluaran agar lebih efisien.")
                    else:
                        print("❌ KURANG BAIK: Pengeluaran Anda sangat tinggi, kurangi pengeluaran.")
                
                # Saran berdasarkan frekuensi transaksi
                total_transaksi = jumlah_pengeluaran + jumlah_pemasukan
                if total_transaksi > 20:
                    print(f"📝 INFO: Anda telah melakukan {total_transaksi} transaksi.")
                    print("   Cukup banyak transaksi. Usahakan lebih selektif dalam berbelanja.")
                
                # Rekomendasi
                print(f"\n🎯 REKOMENDASI:")
                if total_pengeluaran > self.uang_saku_harian:
                    kelebihan = total_pengeluaran - self.uang_saku_harian
                    print(f"   • Pengeluaran Anda melebihi uang saku sebesar Rp {kelebihan:,.0f}")
                    print("   • Mulai buat anggaran harian dan patuhi batas pengeluaran.")
                else:
                    sisa = self.uang_saku_harian - total_pengeluaran
                    print(f"   • Anda berhemat Rp {sisa:,.0f} dari uang saku.")
                    print("   • Sisihkan uang ini untuk tabungan jangka panjang.")
                
                if jumlah_pengeluaran > 0:
                    print(f"   • Rata-rata pengeluaran: Rp {rata_rata_pengeluaran:,.0f}")
                    print("   • Coba kurangi menjadi Rp {:.0f} per transaksi.".format(rata_rata_pengeluaran * 0.8))
if __name__ == "__main__":
    app = KalkulatorUangSaku()
    app.jalankan()
