# Ustaz Nahwiy Bot - Chatbot Pembelajaran Bahasa Arab (Nahwu) MA Kelas 10

Proyek ini adalah aplikasi chatbot berbasis terminal yang dirancang khusus untuk membantu siswa **Madrasah Aliyah (MA) Kelas 10** dalam memahami kaidah tata bahasa Arab (Nahwu). Proyek ini dibuat untuk memenuhi syarat **Ujian Akhir Semester (UAS) Proyek Chatbot Pembelajaran Bahasa Arab Berbasis AI**.

## Identitas Pengembang
*   **Nama:** [Rd.Hilmi Muhammad Faqih]
*   **NIM:** [1232030159]
*   **Program Studi:** Pendidikan Bahasa Arab
*   **Semester:** 6

---

## Spesifikasi Pedagogis & Kurikulum
*   **Maharah/Fokus:** Ilmu Nahwu / Sharaf (Penjelas Kaidah Tata Bahasa Arab)
*   **Target Pengguna:** Siswa MA Kelas 10 (Tingkat Pemula / *Mubtadi'*)
*   **Alasan Pemilihan:** Pembelajaran Nahwu sering kali dianggap abstrak dan kaku oleh siswa pemula. Dengan menggunakan chatbot interaktif, siswa dapat belajar secara mandiri dengan pendekatan dialogis yang kasual namun terstruktur.
*   **Metode Pembelajaran AI:**
    1.  **Sistem Tadarruj (Bertahap):** Penjelasan dimulai dari pengenalan komponen kata (*Isim, Fi'il, Huruf*) sebelum beranjak ke kedudukan kalimat (*I'rab*).
    2.  **Pendekatan Multi-modal (Struktur Terminal):** Menggunakan tata letak penulisan teks, penanda, dan simbol visual terminal untuk memperjelas visualisasi analisis kata.
    3.  **Pendekatan Berbasis Genre:** Mengaitkan materi kaidah dengan jenis teks fungsional kurikulum MA Kelas 10 seperti tema *At-Taa'ruf* (Perkenalan) dan *Al-Hayah al-Yaumiyyah* (Kehidupan Sehari-hari).

---

## Fitur Aplikasi
1.  **Antarmuka Terminal Interaktif:** Menggunakan visualisasi warna, panel, dan tipe font yang menarik berbasis *library* Rich.
2.  **Manajemen Riwayat Sesi (*Conversation History*):** Chatbot mengingat alur percakapan siswa dalam satu sesi interaksi sehingga konteks belajar tidak terputus.
3.  **3 Mode Pembelajaran Utama:**
    *   *Mode 1:* Pembahasan Konsep Dasar (*Isim, Fi'il, Huruf*).
    *   *Mode 2:* Analisis teks kontekstual (Genre materi MA Kelas 10).
    *   *Mode 3:* Kuis Nahwu Interaktif satu per satu soal lengkap dengan umpan balik langsung.
4.  **Sistem Pengaman API Key:** Menggunakan file lingkungan `.env` terenkripsi lokal dan otomatis diabaikan oleh `.gitignore`.

---

## Teknologi & Layanan API yang Digunakan
*   **Bahasa Pemrograman:** Python v3.8+
*   **AI Engine API:** Google Gemini API (`gemini-2.5-flash`) via SDK Resmi `google-genai`
*   **UI Library:** `rich` (untuk rendering layout terminal)
*   **Environment Manager:** `python-dotenv`

---

## Panduan Instalasi dan Penggunaan

### 1. Prasyarat (Prerequisites)
Pastikan Anda sudah menginstal Python (versi 3.8 ke atas) dan Git di komputer Anda.

### 2. Kloning Repositori
```bash
git clone [https://github.com/USERNAME_ANDA/kalam-nahwiy-bot.git](https://github.com/USERNAME_ANDA/kalam-nahwiy-bot.git)
cd kalam-nahwiy-bot