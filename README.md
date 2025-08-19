# 📌 Presence WA Reminder

Sistem **pengingat presensi kedatangan & kepulangan** via WhatsApp menggunakan **[Fonnte API](https://fonnte.com/)**.
Project ini dibuat untuk mengirimkan pesan otomatis di **grup WhatsApp** agar karyawan tidak lupa presensi, dengan jadwal yang fleksibel dan bisa diatur.

---

## ✨ Fitur

* ⏰ **Pengingat Otomatis** sebelum & sesudah jam masuk/pulang.
* 📅 **Kustomisasi Jadwal** per hari kerja (Senin–Kamis, Jumat beda jam).
* 🌍 **Timezone Support** (misalnya WITA dengan `Asia/Makassar`).
* 📩 **Integrasi WhatsApp via Fonnte** (pakai API token).
* 📝 **Logging Otomatis** → semua aktivitas dicatat di file `reminder.log`.
* 🖥️ **Berjalan di Cron Job** (Linux/Ubuntu) tanpa perlu aplikasi tambahan.

---

## 🛠️ Teknologi

* Python 3 (tested di 3.12)
* `requests` (via `apt install python3-requests`)
* `pytz` untuk timezone
* `os`
* `dotenv`
* Cron (Ubuntu)

---

## 📂 Struktur Folder

```
presence-wa-reminder/
├── .env               # Environment
├── reminder.py        # Script utama untuk kirim pesan WA
├── schedule.json      # Konfigurasi jam masuk & pulang
├── reminder.log       # Log eksekusi & error
└── README.md          # Dokumentasi project
```

---

## ⚙️ Konfigurasi

1. `schedule.json`

    ```json
    {
        "timezone": "Asia/Makassar",
        "shifts": {
            "mon-thu": {
                "checkin": "07:30",
                "checkout": "16:00"
            },
            "fri": {
                "checkin": "07:30",
                "checkout": "16:30"
            }
        },
        "reminders": {
            "before_in": -10, // terkirim 10 menit sebelum waktu masuk
            "after_in": 5, // terkirim 5 menit setelah waktu masuk
            "before_out": -10, // terkirim 10 menit sebelum waktu pulang
            "after_out": 5 // terkirim 5 menit setelah waktu pulang
        }
    }
    ```

2. Setup cron job
    > Edit crontab
    ```bash
    crontab -e
    ```
    
    > Tambahkan baris
    ```bash
    * * * * * /usr/bin/python3 /home/ray16/presence-wa-reminder/reminder.py >> /home/ray16/presence-wa-reminder/reminder.log 2>&1
    ```

    > Script akan dicek tiap menit, dan hanya mengirim pesan tepat pada waktu yang sudah diset.
---

## 📜 Log

Cek log real-time:

```bash
tail -f /home/ray16/presence-wa-reminder/reminder.log
```

Contoh output:

```
[SEND] ⏰ Presensi pulang sudah lewat 5 menit! => {"detail":"success! message in queue","id":["115270407"],"process":"pending","quota":{"62895393093231":{"details":"deduced from total quota","quota":998,"remaining":997,"used":1}},"requestid":65152133,"status":true,"target":["120363403005580018@g.us"]}
```

---

## 📌 Catatan

* Pastikan sudah mendaftar di **Fonnte** dan mendapatkan **API Token**.
* Kuota Fonnte terbatas (contoh 1000 pesan/bulan), gunakan pengiriman ke **grup WA** untuk efisiensi.
* Bisa diperluas untuk integrasi dengan sistem HR/absensi lain.
