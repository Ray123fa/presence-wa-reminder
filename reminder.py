import requests, json, sys
from datetime import datetime, timedelta
import pytz, os
from dotenv import load_dotenv

load_dotenv("/home/ray16/presence-wa-reminder/.env")
FONNTE_TOKEN = os.environ.get("FONNTE_TOKEN")
GROUP_TARGET = os.environ.get("GROUP_TARGET")
API_URL = "https://api.fonnte.com/send"

# ==== fungsi kirim pesan ====
def send_message(message: str):
    headers = {"Authorization": FONNTE_TOKEN}
    payload = {"target": GROUP_TARGET, "message": message}
    try:
        r = requests.post(API_URL, headers=headers, data=payload, timeout=10)
        print(f"[SEND] {message} => {r.text}")
    except Exception as e:
        print("Error:", e)

# ==== load config ====
with open("/home/ray16/presence-wa-reminder/schedule.json") as f:
    cfg = json.load(f)

tz = pytz.timezone(cfg["timezone"])
now = datetime.now(tz)
today = now.strftime("%a").lower()  # mon, tue, wed...

# ==== tentukan shift hari ini ====
if today in ["mon","tue","wed","thu"]:
    shift = cfg["shifts"]["mon-thu"]
elif today == "fri":
    shift = cfg["shifts"]["fri"]
else:
    sys.exit(0)  # sabtu/minggu, keluar

# parse jam shift
def parse_time(hm: str):
    h,m = hm.split(":")
    return int(h), int(m)

in_h,in_m = parse_time(shift["checkin"])
out_h,out_m = parse_time(shift["checkout"])

checkin_time = now.replace(hour=in_h, minute=in_m, second=0, microsecond=0)
checkout_time = now.replace(hour=out_h, minute=out_m, second=0, microsecond=0)

# list jadwal reminder
reminders = {
    "before_in": (checkin_time + timedelta(minutes=cfg["reminders"]["before_in"]),
                  f"🌅 Selamat pagi! Jangan lupa presensi masuk jam {shift['checkin']}"),
    "after_in": (checkin_time + timedelta(minutes=cfg["reminders"]["after_in"]),
                 "⏰ Presensi masuk sudah lewat 5 menit!"),
    "before_out": (checkout_time + timedelta(minutes=cfg["reminders"]["before_out"]),
                   f"🏠 Jangan lupa presensi pulang jam {shift['checkout']}"),
    "after_out": (checkout_time + timedelta(minutes=cfg["reminders"]["after_out"]),
                  "⏰ Presensi pulang sudah lewat 5 menit!")
}

# toleransi 30 detik agar pas dengan cron tiap menit
for key,(t,msg) in reminders.items():
    delta = abs((now - t).total_seconds())
    if delta < 30:
        send_message(msg)
