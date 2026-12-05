# PhraseCraft – Aplikasi Menyusun Kalimat Bahasa Inggris

**PhraseCraft** adalah aplikasi permainan edukasi berbasis Python yang membantu pengguna berlatih menyusun kalimat bahasa Inggris. Pengguna diberikan petunjuk kalimat dalam bahasa Indonesia, kemudian diminta menyusun potongan kata bahasa Inggris yang diacak menjadi kalimat yang benar.

Aplikasi ini dibuat sebagai proyek **Tugas Akhir Praktikum Pemrograman Dasar**, sekaligus untuk menerapkan konsep pemrograman Python, *object-oriented programming* (OOP), dan pembuatan antarmuka grafis (GUI).

## Fitur Utama

- **Latihan menyusun kalimat:** pilih kata-kata yang diacak sesuai petunjuk berbahasa Indonesia.
- **Pilihan level:** tersedia dua level bawaan, yaitu *Daily Routine* dan *Animals & Nature*.
- **Mode Normal:** belajar dengan santai tanpa pengurangan nyawa saat jawaban salah.
- **Mode Survival:** mulai dengan tiga nyawa; setiap jawaban salah mengurangi satu nyawa.
- **Sistem skor:** jawaban benar mendapatkan 10 poin. Pada mode Survival, jawaban benar berturut-turut mulai dari jawaban kedua mendapatkan bonus 5 poin.
- **Undo dan Reset Susunan:** membatalkan pilihan kata terakhir atau mengulang penyusunan jawaban.
- **Tambah Materi:** menambahkan soal ke level yang ada atau membuat level baru.
- **Halaman hasil:** menampilkan skor setelah permainan berakhir.

## Teknologi yang Digunakan

- **Python** – bahasa pemrograman utama.
- **CustomTkinter** – antarmuka grafis aplikasi.
- **Tkinter** – kotak dialog informasi dan peringatan.
- **Pillow (PIL)** – memuat ikon atau gambar pendukung.
- **random** – mengacak urutan soal dan potongan kata.

## Struktur Proyek

```text
PhraseCraft/
├── main.py          # Titik masuk aplikasi
├── logic.py         # Logika permainan, skor, level, dan soal
├── ui.py            # Tampilan dan interaksi pengguna
├── assets/          # Opsional: gambar pendukung (PNG)
│   ├── mulai.png
│   ├── survival.png
│   ├── star.png
│   └── trophy.png
└── README.md
```

> Folder `assets` bersifat opsional. Program tetap dapat berjalan tanpa gambar tersebut karena gambar hanya dimuat jika filenya tersedia.

## Instalasi dan Cara Menjalankan

1. Pastikan **Python 3.10 atau versi lebih baru** sudah terpasang.
2. Unduh atau *clone* repository ini.
3. Buka terminal di folder proyek, lalu instal dependensi:

   ```bash
   pip install customtkinter pillow
   ```

4. Jalankan aplikasi:

   ```bash
   python main.py
   ```

> Aplikasi berbasis desktop ini memerlukan lingkungan Python dengan dukungan Tkinter dan tampilan grafis.

## Cara Bermain

1. Buka aplikasi PhraseCraft.
2. Pilih **topik/level** yang ingin dimainkan.
3. Pilih mode **Normal** atau **Survival**, lalu klik **Mulai Main**.
4. Perhatikan petunjuk kalimat dalam bahasa Indonesia.
5. Klik potongan kata bahasa Inggris sesuai urutan kalimat yang benar.
6. Gunakan tombol **Undo** jika ingin membatalkan kata terakhir, atau **Reset Susunan** untuk mengulang susunan.
7. Klik **Periksa Jawaban** untuk mengecek jawaban dan mendapatkan skor.
8. Selesaikan soal untuk melihat halaman hasil.

### Menambahkan Materi

Dari menu utama, klik **+ Tambah Materi**. Pilih level yang sudah tersedia atau buat level baru, isi petunjuk dalam bahasa Indonesia dan jawaban dalam bahasa Inggris, kemudian klik **Simpan Materi**.

**Catatan:** Materi yang ditambahkan saat ini hanya disimpan selama aplikasi berjalan (*in-memory*). Materi baru belum disimpan secara permanen, sehingga akan hilang ketika aplikasi ditutup dan dibuka kembali.

## Penjelasan Singkat Source Code

| File | Fungsi |
| --- | --- |
| `main.py` | Membuat objek `PhraseCraftManager`, menghubungkannya dengan `PhraseCraftGUI`, dan menjalankan aplikasi. |
| `logic.py` | Mengelola level, mengacak soal dan kata, memeriksa jawaban, menghitung skor, serta menjalankan aturan mode Normal dan Survival. |
| `ui.py` | Menampilkan halaman awal, permainan, hasil, dan formulir tambah materi menggunakan CustomTkinter. |

Di dalam `logic.py`, class `SurvivalGameSession` mewarisi `BaseGameSession` dan menambahkan mekanisme bonus *streak*. Pemisahan file logika dan antarmuka membantu membuat kode lebih terstruktur dan mudah dikembangkan.

## Konsep Pemrograman yang Diterapkan

- Variabel dan tipe data
- List dan dictionary
- Percabangan dan perulangan
- Fungsi dan method
- Class, object, dan constructor
- Inheritance dan method overriding
- Validasi input
- Pemrograman GUI

## Pengembangan Selanjutnya

Beberapa fitur yang dapat dikembangkan di masa mendatang adalah penyimpanan materi secara permanen, penambahan lebih banyak level, dan penyempurnaan tampilan halaman hasil.

---

**PhraseCraft** — Belajar menyusun kalimat bahasa Inggris, satu kata demi satu kata.
