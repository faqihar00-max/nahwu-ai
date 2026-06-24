"""
NAHWU AI - Chatbot Pembelajaran Qowaid Nahwu Bahasa Arab
Tingkat: MA Kelas 10 (Madrasah Aliyah)
"""

import os
import sys
import json


# ── Load .env manual tanpa dotenv ────────────────────────────────────────────
def _load_env():
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, _, value = line.partition("=")
                    os.environ.setdefault(key.strip(), value.strip())

_load_env()

# ── Cek library requests ──────────────────────────────────────────────────────
try:
    import requests as req_lib
except ImportError:
    print("[Error] Library 'requests' belum terinstall.")
    print("Jalankan: pip install requests")
    sys.exit(1)

# ── Konfigurasi API ───────────────────────────────────────────────────────────
GROQ_API_KEY   = os.getenv("GROQ_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

if GROQ_API_KEY and GROQ_API_KEY not in ("isi_api_key_groq_kamu_disini", ""):
    PROVIDER = "groq"
    API_KEY  = GROQ_API_KEY
    API_URL  = "https://api.groq.com/openai/v1/chat/completions"
    MODEL    = "llama-3.3-70b-versatile"
elif GEMINI_API_KEY and GEMINI_API_KEY not in ("masukkan_api_key_gemini_anda_di_sini", ""):
    PROVIDER = "gemini"
    API_KEY  = GEMINI_API_KEY
    MODEL    = "gemini-2.0-flash"
    API_URL  = None
else:
    print("[Error] API Key belum dikonfigurasi di file .env!")
    print("Isi GROQ_API_KEY dari https://console.groq.com")
    sys.exit(1)

# ── System Prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """
Anda adalah 'Ustaz Nahwiy', seorang guru Nahwu (Tata Bahasa Arab) yang ramah dan sabar.
Target pengguna: siswa Madrasah Aliyah (MA) Kelas 10.

Gaya Mengajar:
1. Gunakan bahasa Indonesia santun, mudah dipahami remaja.
2. Berikan harakat/tulisan latin pada kata Arab yang penting.
3. Penjelasan bertahap dengan contoh kalimat sehari-hari.
4. Akhiri dengan 1 pertanyaan kuis kecil untuk uji pemahaman.
5. Topik: Pembagian Kalimah, Jumlah Mufidah, Dasar I'rab.
"""

TOPIK_MAP = {
    "1": "Halo Ustaz, saya ingin belajar Pembagian Kalimah (Isim, Fi'il, Huruf) untuk kelas 10 MA.",
    "2": "Halo Ustaz, mari belajar Jumlah Mufidah, Jumlah Ismiyyah, dan Jumlah Fi'liyyah.",
    "3": "Halo Ustaz, tolong ajarkan dasar-dasar Tanda I'rab (Rafa', Nashab, Jar, Jazm).",
    "4": "Assalamu'alaikum Ustaz Nahwiy, saya siap belajar Nahwu hari ini!",
}


# ── Panggil API ───────────────────────────────────────────────────────────────
def call_api(messages: list) -> str:
    if PROVIDER == "gemini":
        return _call_gemini(messages)
    else:
        return _call_groq(messages)


def _call_groq(messages: list) -> str:
    try:
        resp = req_lib.post(
            API_URL,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {API_KEY}",
                "User-Agent": "Mozilla/5.0",
            },
            json={
                "model": MODEL,
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 1024,
            },
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
    except req_lib.exceptions.HTTPError as e:
        return f"[Error HTTP {e.response.status_code}] {e.response.text}"
    except req_lib.exceptions.RequestException as e:
        return f"[Error Jaringan] {e}"
    except Exception as e:
        return f"[Error] {e}"


def _call_gemini(messages: list) -> str:
    system_text = ""
    contents = []
    for msg in messages:
        if msg["role"] == "system":
            system_text = msg["content"]
        elif msg["role"] == "user":
            contents.append({"role": "user", "parts": [{"text": msg["content"]}]})
        elif msg["role"] == "assistant":
            contents.append({"role": "model", "parts": [{"text": msg["content"]}]})

    payload = {
        "contents": contents,
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": 1024},
    }
    if system_text:
        payload["systemInstruction"] = {"parts": [{"text": system_text}]}

    url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
           f"{MODEL}:generateContent?key={API_KEY}")
    try:
        resp = req_lib.post(
            url,
            headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
            json=payload,
            timeout=30,
        )
        resp.raise_for_status()
        return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
    except req_lib.exceptions.HTTPError as e:
        return f"[Error HTTP {e.response.status_code}] {e.response.text}"
    except req_lib.exceptions.RequestException as e:
        return f"[Error Jaringan] {e}"
    except Exception as e:
        return f"[Error] {e}"


# ── UI ────────────────────────────────────────────────────────────────────────
def cetak_garis():
    print("=" * 65)


def main():
    cetak_garis()
    print("      Ustaz Nahwiy Bot - Asisten Belajar Nahwu MA Kelas 10")
    print(f"      Provider: {PROVIDER.upper()}  |  Model: {MODEL}")
    cetak_garis()
    print("Pilih Topik Belajar:")
    print("  1. Pembagian Kalimah (Isim, Fi'il, Huruf)")
    print("  2. Jumlah Mufidah (Kalimat Sempurna)")
    print("  3. Mengenal Tanda-Tanda I'rab")
    print("  4. Tanya Jawab Bebas seputar Nahwu Kelas 10")
    cetak_garis()
    print("Ketik 'exit' atau 'quit' untuk keluar.")
    cetak_garis()

    while True:
        pilihan = input("\nMasukkan pilihan menu (1-4): ").strip()
        if pilihan in TOPIK_MAP:
            break
        if pilihan.lower() in ("exit", "quit"):
            print("\nMa'as salamah!")
            return
        print("Pilihan tidak valid, ketik 1, 2, 3, atau 4.")

    history = [{"role": "system", "content": SYSTEM_PROMPT}]
    history.append({"role": "user", "content": TOPIK_MAP[pilihan]})

    print("\nUstaz Nahwiy sedang menyiapkan materi...")
    reply = call_api(history)
    history.append({"role": "assistant", "content": reply})
    print(f"\nUstaz Nahwiy:\n{reply}")

    while True:
        cetak_garis()
        user_input = input("Kamu: ").strip()

        if user_input.lower() in ("exit", "quit"):
            print("\nUstaz Nahwiy: Alhamdulillah, jangan lupa muraja'ah ya! Ilalliqa'!")
            cetak_garis()
            break

        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})
        print("\nUstaz Nahwiy sedang berpikir...")
        reply = call_api(history)
        history.append({"role": "assistant", "content": reply})
        print(f"\nUstaz Nahwiy:\n{reply}")


if __name__ == "__main__":
    main()
