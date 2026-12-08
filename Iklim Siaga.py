import datetime
import importlib
import inspect
import json
import math
import sys
import time
import urllib.parse
import urllib.request
import flet as ft

# ==================== DATA & KONSTANTA ====================
LV = [
    ("Aman", "#2b9a57", "#ffffff"),
    ("Waspada", "#c99400", "#1a1400"),
    ("Siaga", "#e0700c", "#ffffff"),
    ("Bahaya", "#d13438", "#ffffff"),
]

PR = [
    ("u", "🧑", "Umum"),
    ("p", "🌾", "Petani"),
    ("n", "🎣", "Nelayan"),
    ("l", "🧓", "Lansia & anak"),
]

HZ = {
    "heat": ("🌡️", "Panas terasa"),
    "uv": ("🕶️", "Sinar UV"),
    "wind": ("💨", "Angin kencang"),
    "rain": ("🌧️", "Hujan lebat"),
    "aqi": ("😷", "Polusi udara"),
}

TH = {
    "heat": [32, 36, 41],
    "uv": [6, 8, 11],
    "wind": [39, 50, 62],
    "rain": [5, 10, 20],
    "aqi": [51, 101, 151],
}

UN = {"heat": "°C", "uv": "", "wind": " km/j", "rain": " mm/jam", "aqi": " AQI"}

MAP_STYLES = {
    "satellite": ("Satelit", "World_Imagery"),
    "street": ("Jalan", "World_Street_Map"),
    "topographic": ("Topografi", "World_Topo_Map"),
    "terrain": ("Medan", "World_Terrain_Base"),
}

AD = {
    "heat": {
        "u": [
            "Minum 2–3 liter air putih secara berkala tanpa menunggu haus.",
            "Hindari aktivitas fisik berat di luar ruangan pukul 10.00–15.00.",
            "Gunakan pakaian berbahan katun yang longgar dan berwarna terang.",
        ],
        "p": [
            "Jadwalkan kerja lahan lebih pagi (sebelum 09.00) atau sore (setelah 15.30).",
            "Bawa bekal air minum minimal 2 liter ke sawah/kebun.",
            "Istirahat di tempat teduh setiap 45 menit bekerja.",
        ],
        "n": [
            "Gunakan topi lebar atau penutup kepala selama berada di atas perahu.",
            "Siapkan persediaan air tawar ekstra sebelum berangkat melaut.",
            "Pasang terpal atau naungan darurat di area dek kapal.",
        ],
        "l": [
            "Pastikan lansia dan anak berada di ruangan sejuk dengan sirkulasi udara baik.",
            "Jangan pernah meninggalkan anak atau lansia di dalam kendaraan tertutup.",
            "Kompres air dingin jika muncul tanda pusing, kulit kering, atau lemas.",
        ],
    },
    "uv": {
        "u": [
            "Oleskan tabir surya minimal SPF 30+ dan ulangi setiap 2 jam.",
            "Gunakan kacamata hitam anti-UV dan topi saat berjalan di luar.",
            "Manfaatkan jalur pejalan kaki yang teduh atau gunakan payung.",
        ],
        "p": [
            "Kenakan baju lengan panjang, celana panjang, dan caping lebar.",
            "Pindahkan jadwal pemupukan dan penyemprotan ke pagi hari.",
            "Gunakan kain pelindung leher dari paparan sinar matahari langsung.",
        ],
        "n": [
            "Pakai baju lengan panjang pelindung UV karena pantulan air laut memperkuat radiasi.",
            "Gunakan tabir surya tahan air sebelum berangkat dan oles ulang di tengah hari.",
            "Gunakan kacamata pelindung silau permukaan air.",
        ],
        "l": [
            "Batasi waktu bermain atau berjemur anak dan lansia di bawah pukul 10.00.",
            "Gunakan payung dan pakaian tertutup saat harus keluar rumah.",
            "Perbanyak konsumsi buah tinggi air untuk menjaga kelembapan kulit.",
        ],
    },
    "wind": {
        "u": [
            "Amankan barang ringan di halaman, balkon, dan jemuran agar tidak terbang.",
            "Hindari berteduh atau memarkir kendaraan di bawah pohon tua dan baliho.",
            "Tutup rapat jendela serta pintu rumah yang menghadap arah angin.",
        ],
        "p": [
            "Pasang ajir atau penopang pada tanaman muda yang rentan rebah.",
            "Tunda penyemprotan pestisida/pupuk cair agar tidak terbawa angin.",
            "Periksa kekuatan atap kandang ternak, bedeng, dan rumah kaca.",
        ],
        "n": [
            "Tunda keberangkatan melaut hingga kecepatan angin dan gelombang mereda.",
            "Periksa dan perkuat tali tambatan perahu di dermaga.",
            "Pantau peringatan tinggi gelombang dari BMKG Maritim setempat.",
        ],
        "l": [
            "Tetap berada di dalam ruangan dan jauhi jendela kaca.",
            "Siapkan senter, baterai cadangan, dan isi penuh daya ponsel.",
            "Pastikan akses keluar rumah bebas dari ranting atau benda jatuh.",
        ],
    },
    "rain": {
        "u": [
            "Siapkan jas hujan atau payung sebelum bepergian.",
            "Hindari melintasi jalan tergenang atau arus air deras.",
            "Naikkan barang elektronik dan dokumen penting ke tempat lebih tinggi.",
        ],
        "p": [
            "Buka dan bersihkan saluran drainase lahan agar tanaman tidak terendam.",
            "Tunda penaburan pupuk agar tidak hanyut terbawa aliran air hujan.",
            "Amankan hasil panen di tempat kering dan kedap bocor.",
        ],
        "n": [
            "Waspadai badai petir dan gelombang tinggi; segera menepi jika sudah di laut.",
            "Tunda aktivitas melaut sampai hujan lebat dan angin kencang berhenti.",
            "Pastikan pompa penguras air di perahu berfungsi baik.",
        ],
        "l": [
            "Hindari keluar rumah saat hujan deras untuk mencegah risiko terpeleset.",
            "Simpan obat-obatan rutin dan kartu identitas di tas kedap air.",
            "Pastikan penerangan darurat mudah dijangkau jika listrik padam.",
        ],
    },
    "aqi": {
        "u": [
            "Gunakan masker (minimal KN95/KF94) saat beraktivitas di luar ruangan.",
            "Kurangi olahraga berat di area terbuka atau tepi jalan raya.",
            "Tutup ventilasi rumah yang menghadap jalan padat kendaraan.",
        ],
        "p": [
            "Gunakan masker pelindung pernapasan saat bekerja di lahan terbuka.",
            "Hindari membakar jerami atau sampah pertanian agar polusi tidak memburuk.",
            "Perbanyak minum air hangat untuk membantu melegakan tenggorokan.",
        ],
        "n": [
            "Gunakan masker atau buff penutup hidung saat berada di area pelabuhan padat.",
            "Hindari menghirup asap mesin kapal secara langsung di ruang tertutup.",
            "Bilas wajah dan mata dengan air bersih setelah kembali dari laut.",
        ],
        "l": [
            "Batasi aktivitas anak dan lansia di luar rumah; gunakan air purifier jika ada.",
            "Siapkan obat pernapasan/inhaler bagi penderita asma atau riwayat ISPA.",
            "Segera periksa ke fasilitas kesehatan jika muncul sesak napas atau batuk berat.",
        ],
    },
}

DF = {
    "u": [
        "Isi ulang botol air minum dan bawa saat bepergian.",
        "Periksa dan bersihkan saluran air di sekitar halaman rumah.",
    ],
    "p": [
        "Periksa kondisi parit irigasi dan kelembapan tanah lahan.",
        "Catat perkembangan cuaca dan curah hujan harian untuk kalender tanam.",
    ],
    "n": [
        "Periksa kondisi mesin perahu, tali tambat, dan jaket pelampung.",
        "Cek pembaruan prakiraan tinggi gelombang BMKG sebelum berangkat.",
    ],
    "l": [
        "Siapkan air minum hangat, obat rutin harian, dan kontak darurat keluarga.",
        "Pastikan lantai rumah kering dan pencahayaan ruangan cukup.",
    ],
}

SC = {
    "n": ("Cerah biasa", {"t": 29, "uv": 5, "w": 12, "g": 22, "hu": 65, "r": 0, "c": 1, "aqi": 42, "pm25": 11.2}),
    "p": ("Siang terik", {"t": 35, "uv": 11, "w": 10, "g": 20, "hu": 60, "r": 0, "c": 0, "aqi": 115, "pm25": 41.5}),
    "a": ("Angin kencang", {"t": 29, "uv": 5, "w": 42, "g": 68, "hu": 75, "r": 0, "c": 3, "aqi": 35, "pm25": 8.4}),
    "h": ("Hujan lebat", {"t": 27, "uv": 3, "w": 20, "g": 38, "hu": 92, "r": 24, "c": 82, "aqi": 28, "pm25": 6.1}),
}

HARI_ID = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

# Indeks tab Profil di navigation bar (urutan: Beranda, Siaga, Peta, Belajar, Profil).
TAB_PETA = 2
TAB_PROFIL = 4
MAP_REFRESH_SECONDS = 600

# Nomor darurat nasional. Isi "wa" dengan nomor WhatsApp format internasional tanpa tanda +
# (contoh "628123456789") hanya kalau nomor itu sudah kamu pastikan milik instansinya,
# misalnya BPBD atau kantor Basarnas di daerahmu. Kalau kosong, tombol WhatsApp tidak muncul.
KONTAK_DARURAT = [
    {"no": "112", "nama": "Layanan Darurat Terpadu", "wa": None},
    {"no": "115", "nama": "Basarnas", "wa": None},
    {"no": "117", "nama": "BNPB", "wa": None},
]

# ==================== FUNGSI LOGIKA ====================
def wx(c):
    if c == 0:
        return ("Cerah", "☀️")
    if c < 3:
        return ("Cerah berawan", "⛅")
    if c == 3:
        return ("Berawan", "☁️")
    if c < 50:
        return ("Berkabut", "🌫️")
    if c < 60:
        return ("Gerimis", "🌦️")
    if c < 70:
        return ("Hujan", "🌧️")
    if c >= 95:
        return ("Badai petir", "⛈️")
    if 80 <= c < 95:
        return ("Hujan lokal", "🌧️")
    return ("Berawan", "☁️")


def uvc(u):
    if u < 3:
        return ("Rendah", "#2b9a57")
    if u < 6:
        return ("Sedang", "#c99400")
    if u < 8:
        return ("Tinggi", "#e0700c")
    if u < 11:
        return ("Sangat tinggi", "#d13438")
    return ("Ekstrem", "#8a3fb5")


def aqi_info(aqi):
    if aqi <= 50:
        return ("Baik", "#2b9a57")
    if aqi <= 100:
        return ("Sedang", "#c99400")
    if aqi <= 150:
        return ("Tidak sehat (sensitif)", "#e0700c")
    if aqi <= 200:
        return ("Tidak sehat", "#d13438")
    if aqi <= 300:
        return ("Sangat tidak sehat", "#8a3fb5")
    return ("Berbahaya", "#7e0023")


def bft(k):
    if k < 6:
        return "Tenang"
    if k < 20:
        return "Sepoi lembut"
    if k < 39:
        return "Sedang"
    if k < 50:
        return "Kencang"
    if k < 62:
        return "Sangat kencang"
    return "Badai"


def get_level(v, thresholds):
    if v >= thresholds[2]:
        return 3
    if v >= thresholds[1]:
        return 2
    if v >= thresholds[0]:
        return 1
    return 0


def max_6h(hourly_list, key):
    return max((h[key] for h in hourly_list[:6]), default=0)


def generate_demo(sc_key):
    s = SC[sc_key][1]
    H = []
    now_h = datetime.datetime.now().hour
    for i in range(24):
        h = (now_h + i) % 24
        sun = __builtins__.max(0.0, math.sin((h - 6) / 12 * math.pi))
        k = __builtins__.max(0.0, 1 - abs(h - 14) / 3) if s["r"] else 0.0
        H.append({
            "t": h,
            "temp": round(s["t"] - 7 + 7 * sun - 3 * k),
            "uv": round(s["uv"] * sun * (1 - 0.6 * k), 1),
            "pp": round(15 + 80 * k) if s["r"] else 10,
            "mm": round(s["r"] * k, 1),
            "c": s["c"] if k > 0.3 else (3 if s["r"] else s["c"]),
        })

    D_days = []
    today = datetime.date.today()
    for i in range(5):
        dt = today + datetime.timedelta(days=i)
        day_name = "Hari ini" if i == 0 else ("Besok" if i == 1 else HARI_ID[dt.weekday()])
        D_days.append({
            "day": day_name,
            "date": dt.strftime("%d/%m"),
            "c": s["c"] if i % 2 == 0 else 2,
            "tmax": s["t"] + (i % 2),
            "tmin": s["t"] - 6,
            "pp": 80 if s["r"] else (15 + i * 5),
        })

    n = H[0]
    e = s["hu"] / 100 * 6.105 * math.exp(17.27 * n["temp"] / (237.7 + n["temp"]))
    feel = round(n["temp"] + 0.33 * e - 0.7 * s["w"] / 3.6 - 4)
    return {
        "demo": True,
        "cached": False,
        "pl": "Jakarta (simulasi)",
        "temp": n["temp"],
        "feel": feel,
        "hum": s["hu"],
        "wind": s["w"],
        "gust": s["g"],
        "dir": 240,
        "pres": 1009,
        "mm": n["mm"],
        "c": n["c"],
        "aqi": s["aqi"],
        "pm25": s["pm25"],
        "H": H,
        "D": D_days,
    }


def parse_api(j_wx, j_aq, pl, aq_error=False):
    c = j_wx["current"]
    h = j_wx["hourly"]
    daily = j_wx.get("daily", {})

    curr_hour = c["time"][:13] + ":00"
    k = h["time"].index(curr_hour) if curr_hour in h["time"] else 0
    H = []
    for i in range(k, min(k + 24, len(h["time"]))):
        H.append({
            "t": int(h["time"][i][11:13]),
            "temp": round(h["temperature_2m"][i]),
            "uv": h["uv_index"][i] or 0,
            "pp": h["precipitation_probability"][i] or 0,
            "mm": h["precipitation"][i] or 0,
            "c": h["weather_code"][i],
        })

    D_days = []
    d_times = daily.get("time", [])
    for i in range(min(5, len(d_times))):
        dt = datetime.date.fromisoformat(d_times[i])
        day_name = "Hari ini" if i == 0 else ("Besok" if i == 1 else HARI_ID[dt.weekday()])
        D_days.append({
            "day": day_name,
            "date": dt.strftime("%d/%m"),
            "c": daily["weather_code"][i],
            "tmax": round(daily["temperature_2m_max"][i]),
            "tmin": round(daily["temperature_2m_min"][i]),
            "pp": daily["precipitation_probability_max"][i] or 0,
        })

    aq_curr = j_aq.get("current", {})
    aqi_raw = aq_curr.get("us_aqi")
    pm25_raw = aq_curr.get("pm2_5")
    aq_hourly = j_aq.get("hourly", {})
    aq_times = aq_hourly.get("time") or []
    aqi_hourly_values = aq_hourly.get("us_aqi") or []
    pm25_hourly_values = aq_hourly.get("pm2_5") or []
    weather_time = c.get("time")
    if weather_time in aq_times:
        aq_index = aq_times.index(weather_time)
        if aqi_raw is None and aq_index < len(aqi_hourly_values):
            aqi_raw = aqi_hourly_values[aq_index]
        if pm25_raw is None and aq_index < len(pm25_hourly_values):
            pm25_raw = pm25_hourly_values[aq_index]
    aqi_val = round(aqi_raw) if aqi_raw is not None else None
    pm25_val = round(pm25_raw, 1) if pm25_raw is not None else None

    return {
        "demo": False,
        "cached": False,
        "pl": pl,
        "temp": round(c["temperature_2m"]),
        "feel": round(c["apparent_temperature"]),
        "hum": round(c["relative_humidity_2m"]),
        "wind": round(c["wind_speed_10m"]),
        "gust": round(c["wind_gusts_10m"]),
        "dir": c["wind_direction_10m"],
        "pres": round(c["surface_pressure"]),
        "mm": c["precipitation"],
        "c": c["weather_code"],
        "aqi": aqi_val,
        "pm25": pm25_val,
        "aq_error": aq_error and aqi_val is None,
        "H": H,
        "D": D_days,
    }


def calc_hazards(d):
    uv = round(max_6h(d["H"], "uv"))
    w = max(d["gust"], d["wind"])
    rn = round(max_6h(d["H"], "mm"), 1)
    items = [
        ("heat", d["feel"], f"{d['feel']}°C"),
        ("uv", uv, f"UV {uv}"),
        ("wind", w, f"{w} km/j"),
        ("rain", rn, f"{rn} mm/jam"),
    ]
    aqi = d.get("aqi")
    if aqi is not None:
        pm25 = d.get("pm25")
        pm25_display = f"{pm25}" if pm25 is not None else "—"
        items.append(("aqi", aqi, f"{aqi} AQI (PM2.5: {pm25_display} µg/m³)"))
    return [{"k": k, "s": s, "l": get_level(v, TH[k])} for k, v, s in items]


def reverse_geocode(lat, lon):
    try:
        url = f"https://nomi natim.openstreetmap.org/reverse?lat={lat}&lon={lon}&format=json&zoom=12"
        req = urllib.request.Request(url, headers={"User-Agent": "IklimSiagaMobile/1.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            info = json.loads(resp.read().decode("utf-8"))
            addr = info.get("address", {})
            city = (
                addr.get("city")
                or addr.get("town")
                or addr.get("county")
                or addr.get("suburb")
                or addr.get("village")
            )
            if city:
                return f"{city} ({lat:.2f}, {lon:.2f})"
    except Exception:
        pass
    return f"GPS · {lat:.3f}, {lon:.3f}"


def detect_ip_location():
    try:
        req = urllib.request.Request("https://ipapi.co/json/", headers={"User-Agent": "IklimSiagaMobile/1.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            info = json.loads(resp.read().decode("utf-8"))
            lat = info.get("latitude")
            lon = info.get("longitude")
            city = info.get("city")
            if lat and lon:
                label = f"{city} ({lat:.2f}, {lon:.2f})" if city else f"GPS · {lat:.3f}, {lon:.3f}"
                return float(lat), float(lon), label
    except Exception:
        pass
    return None


def load_weather(lat, lon, pl):
    """Ambil cuaca (wajib) dan kualitas udara (opsional), lalu rapikan lewat parse_api.

    Melempar exception kalau data cuaca gagal diambil; pemanggil yang memutuskan mau
    memakai cache, data simulasi, atau menampilkan pesan gagal. Nilai kualitas udara
    yang tidak tersedia tetap kosong agar tidak terlihat seperti data pengukuran.
    """
    wx_url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,"
        "weather_code,surface_pressure,wind_speed_10m,wind_direction_10m,wind_gusts_10m"
        "&hourly=temperature_2m,precipitation,precipitation_probability,weather_code,uv_index"
        "&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max"
        "&forecast_days=5&timezone=auto"
    )
    aq_url = (
        f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}"
        "&current=us_aqi,pm2_5&hourly=us_aqi,pm2_5&timezone=auto"
    )
    req_wx = urllib.request.Request(wx_url, headers={"User-Agent": "IklimSiagaMobile/1.0"})
    with urllib.request.urlopen(req_wx, timeout=8) as resp_wx:
        raw_wx = json.loads(resp_wx.read().decode("utf-8"))

    raw_aq = {}
    aq_error = False
    try:
        req_aq = urllib.request.Request(aq_url, headers={"User-Agent": "IklimSiagaMobile/1.0"})
        with urllib.request.urlopen(req_aq, timeout=6) as resp_aq:
            raw_aq = json.loads(resp_aq.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError):
        aq_error = True

    return parse_api(raw_wx, raw_aq, pl, aq_error)


def search_places(query):
    """Cari nama tempat lewat Open-Meteo Geocoding API; kembalikan paling banyak 6 hasil."""
    q = urllib.parse.quote(query.strip())
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={q}&count=6&language=id&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": "IklimSiagaMobile/1.0"})
    with urllib.request.urlopen(req, timeout=8) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    hasil = []
    for r in raw.get("results") or []:
        lat, lon = r.get("latitude"), r.get("longitude")
        if lat is None or lon is None:
            continue
        nama = r.get("name") or "Tanpa nama"
        wilayah = [r.get("admin2"), r.get("admin1")]
        if r.get("country_code") == "ID":
            label = ", ".join(x for x in (nama, r.get("admin1")) if x)
        else:
            wilayah.append(r.get("country"))
            label = ", ".join(x for x in (nama, r.get("country")) if x)
        hasil.append({
            "name": nama,
            "sub": ", ".join(x for x in wilayah if x),
            "label": label,
            "lat": float(lat),
            "lon": float(lon),
        })
    return hasil


def map_image_url(lat, lon, zoom=6, style="satellite", width=1200, height=760):
    """Build an Esri basemap image URL centered on the requested coordinates."""
    service = MAP_STYLES.get(style)
    if service is None:
        raise ValueError(f"Unknown map style: {style}")
    xmin, ymin, xmax, ymax = satellite_map_extent(lat, lon, zoom, width, height)
    bbox = f"{xmin},{ymin},{xmax},{ymax}"
    params = urllib.parse.urlencode(
        {
            "bbox": bbox,
            "bboxSR": "3857",
            "size": f"{width},{height}",
            "imageSR": "3857",
            "format": "jpg",
            "f": "image",
        }
    )
    return (
        "https://server.arcgisonline.com/ArcGIS/rest/services/"
        f"{service[1]}/MapServer/export?{params}"
    )


def satellite_image_url(lat, lon, zoom=6, width=1200, height=760):
    return map_image_url(lat, lon, zoom, "satellite", width, height)


def windy_url(lat, lon, overlay, zoom=6):
    """Build a top-level Windy map URL for the selected location and overlay."""
    windy_overlay = {"aqi": "pm2p5"}.get(overlay, overlay)
    return f"https://www.windy.com/?{windy_overlay},{lat:.4f},{lon:.4f},{zoom}"


def satellite_map_extent(lat, lon, zoom, width=1200, height=760):
    earth_radius = 6378137
    world_pixels = 256 * (2**zoom)
    meters_per_pixel = 2 * math.pi * earth_radius / world_pixels
    lat = max(-85.05112878, min(85.05112878, lat))
    center_x = earth_radius * math.radians(lon)
    center_y = earth_radius * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
    half_width = meters_per_pixel * width / 2
    half_height = meters_per_pixel * height / 2
    return (
        center_x - half_width,
        center_y - half_height,
        center_x + half_width,
        center_y + half_height,
    )


def weather_map_grid_points(lat, lon, zoom, columns=5, rows=5, width=1200, height=760):
    xmin, ymin, xmax, ymax = satellite_map_extent(lat, lon, zoom, width, height)
    earth_radius = 6378137
    points = []
    for row in range(rows):
        y_ratio = (row + 0.5) / rows
        y = ymax - y_ratio * (ymax - ymin)
        point_lat = math.degrees(math.atan(math.sinh(y / earth_radius)))
        for column in range(columns):
            x_ratio = (column + 0.5) / columns
            x = xmin + x_ratio * (xmax - xmin)
            point_lon = math.degrees(x / earth_radius)
            points.append(
                {
                    "latitude": point_lat,
                    "longitude": point_lon,
                    "x": x_ratio * 1200,
                    "y": y_ratio * 760,
                    "is_selected": row == rows // 2 and column == columns // 2,
                }
            )
    return points


def load_weather_map_points(lat, lon, zoom, layer, width=1200, height=760):
    points = weather_map_grid_points(lat, lon, zoom, width=width, height=height)
    latitudes = ",".join(f"{point['latitude']:.4f}" for point in points)
    longitudes = ",".join(f"{point['longitude']:.4f}" for point in points)
    if layer == "aqi":
        base_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
        variables = "us_aqi"
        value_key = "us_aqi"
    else:
        base_url = "https://api.open-meteo.com/v1/forecast"
        variables = "wind_speed_10m" if layer == "wind" else "precipitation"
        value_key = "wind_speed_10m" if layer == "wind" else "precipitation"

    params = urllib.parse.urlencode(
        {
            "latitude": latitudes,
            "longitude": longitudes,
            "current": variables,
            "timezone": "auto",
        }
    )
    request = urllib.request.Request(
        f"{base_url}?{params}",
        headers={"User-Agent": "IklimSiagaMobile/1.0"},
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        raw = json.loads(response.read().decode("utf-8"))
    if isinstance(raw, dict):
        raw = [raw]

    result = []
    for point, entry in zip(points, raw):
        current = entry.get("current", {})
        value = current.get(value_key)
        if value is None:
            continue
        result.append(
            {
                **point,
                "value": float(value),
            }
        )
    if not result:
        raise ValueError("No current map data was returned for the selected layer.")
    return result


def weather_map_overlay_controls(points, layer, width, height):
    controls = []
    wind_waves = []
    pulsing_markers = []
    marker_size = 48

    for point in points:
        value = point["value"]
        x = point["x"] / 1200 * width
        y = point["y"] / 760 * height
        left = x - marker_size / 2
        top = y - marker_size / 2

        if layer == "wind":
            color = "#2b9a57" if value < 10 else "#c99400" if value < 20 else "#e0700c" if value < 40 else "#d13438"
            if point.get("is_selected"):
                for phase in (0, 1 / 3, 2 / 3):
                    wave = ft.Container(
                        left=x - 32,
                        top=y - 32,
                        width=64,
                        height=64,
                        opacity=0.85 * (1 - phase),
                        border=ft.Border.all(2, "#ffffff"),
                        border_radius=32,
                        scale=0.8 + phase,
                        animate_scale=ft.Animation(900, ft.AnimationCurve.LINEAR),
                        animate_opacity=ft.Animation(900, ft.AnimationCurve.LINEAR),
                    )
                    controls.append(wave)
                    wind_waves.append({"control": wave, "phase": phase})
            controls.append(
                ft.Container(
                    left=left,
                    top=top,
                    width=marker_size,
                    height=marker_size,
                    bgcolor=color,
                    opacity=0.9,
                    border=ft.Border.all(2, "#ffffff"),
                    border_radius=marker_size / 2,
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=0,
                        controls=[
                            ft.Text(f"{value:.0f}", size=14, weight=ft.FontWeight.BOLD, color="#ffffff"),
                        ],
                    ),
                )
            )
        elif layer == "aqi":
            color = (
                "#2b9a57"
                if value < TH["aqi"][0]
                else "#c99400"
                if value < TH["aqi"][1]
                else "#e0700c"
                if value < TH["aqi"][2]
                else "#d13438"
                if value <= 200
                else "#8a3fb5"
                if value <= 300
                else "#7e0023"
            )
            marker = ft.Container(
                left=left,
                top=top,
                width=marker_size,
                height=marker_size,
                bgcolor=color,
                opacity=0.92,
                border=ft.Border.all(2, "#ffffff"),
                border_radius=marker_size / 2,
                scale=1,
                animate_scale=ft.Animation(900, ft.AnimationCurve.EASE_IN_OUT),
                content=ft.Text(
                    f"{value:.0f}",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color="#ffffff",
                    text_align=ft.TextAlign.CENTER,
                ),
            )
            controls.append(marker)
            pulsing_markers.append(marker)
        else:
            color = "#dceef5" if value < 0.1 else "#49a5e8" if value < 1 else "#236bd1" if value < 5 else "#7c3dbb" if value < 15 else "#d13438"
            controls.append(
                ft.Container(
                    left=left,
                    top=top,
                    width=marker_size,
                    height=marker_size,
                    bgcolor=color,
                    opacity=0.9,
                    border=ft.Border.all(2, "#ffffff"),
                    border_radius=marker_size / 2,
                    content=ft.Text(
                        f"{value:.1f}",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color="#ffffff",
                        text_align=ft.TextAlign.CENTER,
                    ),
                )
            )

    return controls, wind_waves, pulsing_markers


# ==================== APLIKASI UTAMA FLET ====================
def main(page: ft.Page):
    page.title = "IklimSiaga: Adaptasi Perubahan Iklim (SDG 13)"
    page.bgcolor = "#eaf3f4"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0

    saved_loc = {"lat": -6.2, "lon": 106.82, "pl": "Jakarta (default)"}

    state = {
        "tab": 0,
        "pr": "u",
        "dn": {},
        "sc": "p",
        "lat": saved_loc["lat"],
        "lon": saved_loc["lon"],
        "pl": saved_loc["pl"],
        "gps_loading": False,
        "data": generate_demo("p"),
        "cache": None,
        "running": True,
        # Asal koordinat "lokasi saya": default (Jakarta bawaan), gps, atau ip (perkiraan).
        "loc_src": "default",
        # Saat melihat lokasi lain: {"lat", "lon", "pl"} dan data cuacanya. Lokasi saya tidak disentuh.
        "view": None,
        "view_data": None,
        "results": [],
        "search_msg": "",
        "searching": False,
        "map_zoom": 6,
        "map_style": "satellite",
        "map_layer": "wind",
        "map_points": None,
        "map_points_key": None,
        "map_loading_key": None,
        "wind_waves": [],
        "aqi_pulses": [],
        "map_animation_frame": 0,
        "map_error": "",
        "map_error_key": None,
        "windy_error": "",
        "call_note": "",
    }

    # Coba inisialisasi Geolocator native jika paket flet-geolocator terpasang
    geolocator = None
    try:
        fg = importlib.import_module("flet_geolocator")
        geolocator = fg.Geolocator(
            configuration=fg.GeolocatorConfiguration(accuracy=fg.GeolocatorPositionAccuracy.HIGH)
        )
        page.overlay.append(geolocator)
    except Exception:
        if hasattr(ft, "Geolocator"):
            try:
                geolocator = ft.Geolocator()
                page.overlay.append(geolocator)
            except Exception:
                geolocator = None

    # Komponen Jam Real-Time (Lifetime Clock)
    clock_time_txt = ft.Text(
        f"🕒 {datetime.datetime.now().strftime('%H:%M:%S')}",
        size=15,
        weight=ft.FontWeight.BOLD,
        color="#0b7a75",
    )
    clock_date_txt = ft.Text(
        datetime.datetime.now().strftime("%d %b %Y"),
        size=11,
        color="#587681",
    )

    def start_lifetime_clock():
        def _tick():
            next_map_refresh = time.monotonic() + MAP_REFRESH_SECONDS
            while state["running"]:
                now = datetime.datetime.now()
                hari = HARI_ID[now.weekday()]
                clock_time_txt.value = f"🕒 {now.strftime('%H:%M:%S')}"
                clock_date_txt.value = f"{hari}, {now.strftime('%d %b %Y')}"
                if state["tab"] == TAB_PETA:
                    state["map_animation_frame"] += 1
                    if state["map_layer"] == "wind":
                        for item in state["wind_waves"]:
                            item["phase"] = (item["phase"] + 0.12) % 1
                            item["control"].scale = 0.8 + item["phase"]
                            item["control"].opacity = 0.85 * (1 - item["phase"])
                    elif state["map_layer"] == "aqi":
                        scale = 1.04 if state["map_animation_frame"] % 2 else 1
                        for marker in state["aqi_pulses"]:
                            marker.scale = scale
                if state["tab"] == TAB_PETA and time.monotonic() >= next_map_refresh:
                    next_map_refresh = time.monotonic() + MAP_REFRESH_SECONDS
                    refresh_map()
                try:
                    page.update()
                except Exception:
                    break
                time.sleep(1)

        page.run_thread(_tick)

    body_container = ft.Container(
        expand=True,
        padding=ft.Padding.only(left=14, right=14, top=10, bottom=10),
    )

    # Satu instance dipakai di Beranda dan Peta supaya teks yang diketik tidak hilang
    # saat layar digambar ulang.
    search_field = ft.TextField(
        hint_text="Cari kota atau desa lain",
        dense=True,
        expand=True,
        text_size=13,
        border_radius=12,
        bgcolor="#ffffff",
        border_color="#d3e2e6",
        on_submit=lambda _: do_search(),
    )

    def card_box(controls, border_left_color=None, padding=14):
        border = ft.Border.all(1, "#d3e2e6")
        if border_left_color:
            border = ft.Border.only(
                left=ft.BorderSide(7, border_left_color),
                top=ft.BorderSide(1, "#d3e2e6"),
                right=ft.BorderSide(1, "#d3e2e6"),
                bottom=ft.BorderSide(1, "#d3e2e6"),
            )
        return ft.Container(
            content=ft.Column(controls, spacing=6),
            bgcolor="#ffffff",
            border=border,
            border_radius=16,
            padding=padding,
        )

    def fetch_weather(_=None):
        def _worker():
            # Saat melihat lokasi lain, tombol perbarui hanya menyegarkan lokasi itu.
            if state["view"]:
                v = state["view"]
                try:
                    state["view_data"] = load_weather(v["lat"], v["lon"], v["pl"])
                except Exception:
                    state["search_msg"] = "Gagal memperbarui. Periksa koneksi internet."
                render()
                return

            try:
                parsed = load_weather(state["lat"], state["lon"], state["pl"])
                state["data"] = parsed
                state["cache"] = parsed
            except Exception:
                if state["cache"]:
                    cached = dict(state["cache"])
                    cached["cached"] = True
                    state["data"] = cached
                else:
                    state["data"] = generate_demo(state["sc"])
            render()

        page.run_thread(_worker)

    def use_gps_location(_=None):
        def _gps_worker():
            state["gps_loading"] = True
            render()
            found = False

            # 1. Coba GPS perangkat (Android/iOS)
            if geolocator is not None:
                try:
                    pos = geolocator.get_current_position()
                    if pos:
                        state["lat"] = pos.latitude
                        state["lon"] = pos.longitude
                        state["pl"] = reverse_geocode(pos.latitude, pos.longitude)
                        state["loc_src"] = "gps"
                        found = True
                except Exception:
                    pass

            # 2. Fallback lokasi otomatis berbasis jaringan jika sensor tidak tersedia
            if not found:
                res = detect_ip_location()
                if res:
                    state["lat"], state["lon"], state["pl"] = res
                    state["loc_src"] = "ip"
                    found = True

            state["gps_loading"] = False
            if found:
                fetch_weather()
            else:
                render()
                fetch_weather()

        page.run_thread(_gps_worker)

    def change_role(key):
        state["pr"] = key
        render()

    def change_scenario(key):
        state["sc"] = key
        state["data"] = generate_demo(key)
        render()

    def toggle_action(key_id, checked):
        if checked:
            state["dn"][key_id] = 1
        else:
            state["dn"].pop(key_id, None)
        if state["tab"] == TAB_PROFIL:
            render()

    # ==================== LOKASI LAIN, TELEPON, PENCARIAN ====================
    def current_data():
        """Data yang tampil di layar: lokasi yang sedang dilihat, atau lokasi saya."""
        if state["view"] and state["view_data"]:
            return state["view_data"]
        return state["data"]

    def current_loc():
        if state["view"]:
            v = state["view"]
            return v["lat"], v["lon"], v["pl"]
        return state["lat"], state["lon"], state["pl"]

    async def launch_any(url):
        """Buka URL atau skema (tel:, https:) dengan API yang ada di versi Flet terpasang.

        Di sebagian versi Flet launch_url berupa coroutine, di versi lain fungsi biasa.
        Keduanya ditangani supaya tombol tidak diam saja kalau salah satunya tidak ada.
        """
        try:
            hasil = page.launch_url(url)
            if inspect.isawaitable(hasil):
                hasil = await hasil
            if hasil is not False:
                return True
        except Exception:
            pass
        try:
            launcher = getattr(ft, "UrlLauncher", None)
            if launcher is not None:
                hasil = launcher().launch_url(url)
                if inspect.isawaitable(hasil):
                    hasil = await hasil
                return hasil is not False
        except Exception:
            pass
        return False

    def open_url(url, on_fail=None):
        async def _go():
            if not await launch_any(url) and on_fail:
                on_fail()

        page.run_task(_go)

    def call_number(no):
        state["call_note"] = ""

        def _gagal():
            state["call_note"] = f"Tidak bisa membuka aplikasi telepon. Hubungi {no} langsung dari ponselmu."
            render()

        # tel: membuka aplikasi telepon dengan nomor terisi; panggilan baru jalan setelah ditekan.
        open_url(f"tel:{no}", on_fail=_gagal)

    def share_location(_=None):
        if state["loc_src"] == "default":
            # Koordinat bawaan adalah Jakarta. Mengirimnya saat darurat bisa menyesatkan penolong.
            state["call_note"] = "Tekan Gunakan GPS di Beranda dulu supaya lokasi yang dikirim bukan lokasi bawaan."
            render()
            return

        state["call_note"] = ""
        perkiraan = " (perkiraan dari jaringan, bisa meleset beberapa kilometer)" if state["loc_src"] == "ip" else ""
        teks = (
            f"Saya butuh bantuan. Lokasi saya{perkiraan}: "
            f"https://maps.google.com/?q={state['lat']:.5f},{state['lon']:.5f}"
        )

        def _gagal():
            state["call_note"] = "Tidak bisa membuka WhatsApp di perangkat ini."
            render()

        # wa.me/?text= membuka WhatsApp dengan pesan terisi dan meminta kamu memilih penerimanya.
        open_url("https://wa.me/?text=" + urllib.parse.quote(teks), on_fail=_gagal)

    def do_search(_=None):
        q = (search_field.value or "").strip()
        if len(q) < 2:
            state["results"] = []
            state["search_msg"] = "Ketik minimal 2 huruf nama kota atau desa."
            render()
            return

        def _worker():
            state["searching"] = True
            state["search_msg"] = ""
            render()
            try:
                hasil = search_places(q)
                state["results"] = hasil
                state["search_msg"] = "" if hasil else f'Tidak ada hasil untuk "{q}".'
            except Exception:
                state["results"] = []
                state["search_msg"] = "Pencarian gagal. Periksa koneksi internet."
            state["searching"] = False
            render()

        page.run_thread(_worker)

    def pick_place(res):
        def _worker():
            state["searching"] = True
            state["search_msg"] = f"Memuat cuaca {res['name']}..."
            render()
            try:
                data = load_weather(res["lat"], res["lon"], res["label"])
            except Exception:
                # Data simulasi untuk kota sungguhan akan menyesatkan, jadi tetap di lokasi saya.
                state["searching"] = False
                state["search_msg"] = f"Gagal memuat cuaca {res['name']}. Periksa koneksi internet."
                render()
                return
            state["view"] = {"lat": res["lat"], "lon": res["lon"], "pl": res["label"]}
            state["view_data"] = data
            state["results"] = []
            state["search_msg"] = ""
            state["searching"] = False
            search_field.value = ""
            render()

        page.run_thread(_worker)

    def back_to_mine(_=None):
        state["view"] = None
        state["view_data"] = None
        state["search_msg"] = ""
        render()

    def clear_results(_=None):
        state["results"] = []
        state["search_msg"] = ""
        render()

    def set_map_zoom(change):
        state["map_zoom"] = max(2, min(15, state["map_zoom"] + change))
        render()

    def set_map_layer(key):
        state["map_layer"] = key
        state["map_error"] = ""
        state["map_error_key"] = None
        render()

    def set_map_style(key):
        state["map_style"] = key
        render()

    def refresh_map():
        state["map_points_key"] = None
        state["map_error"] = ""
        state["map_error_key"] = None
        fetch_weather()
        render()

    def open_windy_map():
        lat, lon, _ = current_loc()
        state["windy_error"] = ""

        def _failed():
            state["windy_error"] = "Tidak bisa membuka Windy. Periksa koneksi internet lalu coba lagi."
            render()

        open_url(windy_url(lat, lon, state["map_layer"], state["map_zoom"]), on_fail=_failed)

    def ensure_map_data(lat, lon, image_width, image_height):
        key = (round(lat, 3), round(lon, 3), state["map_zoom"], state["map_layer"], image_width, image_height)
        if (
            state["map_points_key"] == key
            or state["map_loading_key"] == key
            or state["map_error_key"] == key
        ):
            return

        state["map_loading_key"] = key
        state["map_error"] = ""

        def _worker():
            try:
                points = load_weather_map_points(lat, lon, key[2], key[3], key[4], key[5])
            except Exception:
                if state["map_loading_key"] == key:
                    state["map_error"] = "Data lapisan gagal dimuat. Periksa koneksi lalu ketuk muat ulang."
                    state["map_error_key"] = key
                    state["map_loading_key"] = None
                render()
                return

            if state["map_loading_key"] == key:
                state["map_points"] = points
                state["map_points_key"] = key
                state["map_loading_key"] = None
            render()

        page.run_thread(_worker)

    def view_banner():
        v = state["view"]
        if not v:
            return None
        return ft.Container(
            bgcolor="#fff4e0",
            border=ft.Border.all(1, "#e0700c"),
            border_radius=14,
            padding=10,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Column(
                        expand=True,
                        spacing=1,
                        controls=[
                            ft.Text(f"Melihat: {v['pl']}", size=13, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                            ft.Text(f"Lokasimu tidak berubah ({state['pl']}).", size=11, color="#587681"),
                        ],
                    ),
                    ft.FilledButton(
                        content="Lokasi saya",
                        bgcolor="#0b7a75",
                        color="#ffffff",
                        on_click=back_to_mine,
                    ),
                ],
            ),
        )

    def search_block():
        controls = [
            ft.Row(
                spacing=6,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    search_field,
                    ft.IconButton(
                        icon=ft.Icons.SEARCH,
                        icon_size=20,
                        icon_color="#ffffff",
                        bgcolor="#0b7a75",
                        tooltip="Cari lokasi",
                        on_click=do_search,
                    ),
                ],
            )
        ]
        pesan = state["search_msg"] or ("Mencari..." if state["searching"] else "")
        if pesan:
            controls.append(ft.Text(pesan, size=12, color="#587681"))
        for r in state["results"]:
            baris = [ft.Text(r["name"], size=13, weight=ft.FontWeight.BOLD, color="#0f2c35")]
            if r["sub"]:
                baris.append(ft.Text(r["sub"], size=11, color="#587681"))
            controls.append(
                ft.Container(
                    ink=True,
                    on_click=lambda _, res=r: pick_place(res),
                    bgcolor="#ffffff",
                    border=ft.Border.all(1, "#d3e2e6"),
                    border_radius=12,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=8),
                    content=ft.Column(spacing=0, controls=baris),
                )
            )
        if state["results"]:
            controls.append(
                ft.FilledButton(content="Tutup hasil", bgcolor="#587681", color="#ffffff", on_click=clear_results)
            )
        return ft.Column(spacing=6, controls=controls)

    def contact_card():
        baris = [
            ft.Text("Kontak darurat", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35"),
            ft.Text("Ketuk ikon telepon untuk langsung menelepon.", size=12, color="#587681"),
        ]
        for k in KONTAK_DARURAT:
            tombol = [
                ft.IconButton(
                    icon=ft.Icons.CALL,
                    icon_color="#ffffff",
                    bgcolor="#d13438",
                    tooltip=f"Telepon {k['no']}",
                    on_click=lambda _, no=k["no"]: call_number(no),
                )
            ]
            if k.get("wa"):
                tombol.append(
                    ft.IconButton(
                        icon=ft.Icons.CHAT,
                        icon_color="#ffffff",
                        bgcolor="#25d366",
                        tooltip=f"WhatsApp {k['nama']}",
                        on_click=lambda _, nomor=k["wa"]: open_url(f"https://wa.me/{nomor}"),
                    )
                )
            baris.append(
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Column(
                            spacing=0,
                            controls=[
                                ft.Text(k["no"], size=18, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                                ft.Text(k["nama"], size=12, color="#587681"),
                            ],
                        ),
                        ft.Row(spacing=6, controls=tombol),
                    ],
                )
            )
        baris.append(
            ft.FilledButton(
                content="Kirim lokasi via WhatsApp",
                bgcolor="#25d366",
                color="#ffffff",
                on_click=share_location,
            )
        )
        if state["call_note"]:
            baris.append(ft.Text(state["call_note"], size=12, color="#d13438"))
        return card_box(border_left_color="#d13438", controls=baris)

    # ==================== VIEW 0: BERANDA ====================
    def build_beranda():
        d = current_data()
        pr = state["pr"]
        z = calc_hazards(d)
        top_lv = max(x["l"] for x in z)
        lv_name, lv_col, _ = LV[top_lv]
        hl = sorted([x for x in z if x["l"] > 0], key=lambda x: x["l"], reverse=True)
        w_desc, w_icon = wx(d["c"])

        items = [
            # Header + Jam Lifetime
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text("🌏 IklimSiaga", size=20, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                            ft.Text("Adaptasi iklim & kualitas udara", size=12, color="#587681"),
                        ],
                    ),
                    ft.Container(
                        bgcolor="#ffffff",
                        border=ft.Border.all(1, "#d3e2e6"),
                        border_radius=12,
                        padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                            spacing=1,
                            controls=[clock_time_txt, clock_date_txt],
                        ),
                    ),
                ],
            ),
            # Baris Lokasi GPS & Tombol Refresh
            ft.Row(
                wrap=True,
                spacing=6,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.FilledButton(
                        content="Mencari GPS..." if state["gps_loading"] else "📍 Gunakan GPS",
                        bgcolor="#0b7a75",
                        color="#ffffff",
                        on_click=use_gps_location,
                        disabled=state["gps_loading"],
                        visible=not state["view"],
                    ),
                    ft.Container(
                        content=ft.Text(d["pl"], size=12, weight=ft.FontWeight.W_600, color="#0f2c35"),
                        bgcolor="#ffffff",
                        border=ft.Border.all(1, "#d3e2e6"),
                        border_radius=20,
                        padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                    ),
                    ft.Container(
                        content=ft.Text(
                            "DEMO"
                            if d.get("demo")
                            else ("OFFLINE" if d.get("cached") else "● LIVE"),
                            size=11,
                            weight=ft.FontWeight.BOLD,
                            color="#e0700c" if (d.get("demo") or d.get("cached")) else "#2b9a57",
                        ),
                        bgcolor="#ffffff",
                        border=ft.Border.all(1, "#d3e2e6"),
                        border_radius=20,
                        padding=ft.Padding.symmetric(horizontal=8, vertical=6),
                    ),
                    ft.IconButton(
                        icon=ft.Icons.REFRESH,
                        icon_size=18,
                        icon_color="#0f2c35",
                        bgcolor="#ffffff",
                        tooltip="Perbarui data",
                        on_click=fetch_weather,
                    ),
                ],
            ),
        ]

        banner = view_banner()
        if banner:
            items.append(banner)
        items.append(search_block())

        # Skenario Simulasi jika Demo
        if d.get("demo"):
            items.append(ft.Text("Coba kondisi cuaca (mode simulasi):", size=12, color="#587681"))
            items.append(
                ft.Row(
                    wrap=True,
                    spacing=6,
                    controls=[
                        ft.Chip(
                            label=ft.Text(name, size=12),
                            selected=(k == state["sc"]),
                            selected_color="#0b7a75",
                            on_select=lambda _, key=k: change_scenario(key),
                        )
                        for k, (name, _) in SC.items()
                    ],
                )
            )

        # Pilihan Peran
        items.append(ft.Text("Peran saya:", size=12, color="#587681"))
        items.append(
            ft.Row(
                wrap=True,
                spacing=6,
                controls=[
                    ft.Chip(
                        label=ft.Text(f"{icon} {name}", size=12),
                        selected=(k == pr),
                        selected_color="#0b7a75",
                        on_select=lambda _, key=k: change_role(key),
                    )
                    for k, icon, name in PR
                ],
            )
        )

        # Hero Card
        items.append(
            ft.Container(
                gradient=ft.LinearGradient(
                    begin=ft.Alignment(-1, -1),
                    end=ft.Alignment(1, 1),
                    colors=["#0b6f78", "#2c5fa8"],
                ),
                border_radius=18,
                padding=18,
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text(f"{d['temp']}°", size=54, weight=ft.FontWeight.BOLD, color="#ffffff"),
                                ft.Text(f"{w_desc} · terasa {d['feel']}°", size=14, color="#ffffff"),
                            ],
                        ),
                        ft.Text(w_icon, size=56),
                    ],
                ),
            )
        )

        # Kartu Risiko
        risk_desc = (
            " · ".join(f"{HZ[x['k']][1]} ({LV[x['l']][0]})" for x in hl)
            if hl
            else "Semua indikator masih di bawah ambang Waspada."
        )
        items.append(
            card_box(
                border_left_color=lv_col,
                controls=[
                    ft.Text("STATUS ADAPTASI HARI INI", size=11, color="#587681", weight=ft.FontWeight.BOLD),
                    ft.Text(lv_name, size=24, weight=ft.FontWeight.W_800, color=lv_col),
                    ft.Text(risk_desc, size=13, color="#0f2c35"),
                ],
            )
        )

        # Grid 6 Metrik
        u0 = d["H"][0]["uv"]
        u_lbl, u_col = uvc(u0)
        aqi_val = d.get("aqi")
        if aqi_val is None:
            aqi_lbl = "Gagal memuat" if d.get("aq_error") else "Tidak tersedia"
            aqi_col = "#d13438" if d.get("aq_error") else "#587681"
            aqi_display = "— AQI"
            pm25_display = "Ketuk ↻ untuk coba lagi" if d.get("aq_error") else "PM2.5 tidak tersedia"
        else:
            aqi_lbl, aqi_col = aqi_info(aqi_val)
            aqi_display = f"{aqi_val} AQI"
            pm25_display = f"PM2.5 {d.get('pm25', '—')}"
        pp_6h = max_6h(d["H"], "pp")
        hum_desc = "Sangat lembap" if d["hum"] > 80 else ("Lembap" if d["hum"] > 60 else "Nyaman")

        def metric_tile(title, val, sub, sub_color="#587681"):
            return ft.Container(
                expand=True,
                bgcolor="#ffffff",
                border=ft.Border.all(1, "#d3e2e6"),
                border_radius=16,
                padding=12,
                content=ft.Column(
                    spacing=2,
                    controls=[
                        ft.Text(title, size=12, color="#587681"),
                        ft.Text(val, size=19, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                        ft.Text(sub, size=12, color=sub_color, weight=ft.FontWeight.W_600),
                    ],
                ),
            )

        items.append(
            ft.Column(
                spacing=10,
                controls=[
                    ft.Row(
                        spacing=10,
                        controls=[
                            metric_tile("😷 Polusi Udara", aqi_display, f"{aqi_lbl} · {pm25_display}", aqi_col),
                            metric_tile("☀️ Indeks UV", f"{round(u0)}", u_lbl, u_col),
                        ],
                    ),
                    ft.Row(
                        spacing=10,
                        controls=[
                            metric_tile("💨 Angin", f"{d['wind']} km/j", f"{bft(d['wind'])} · gust {d['gust']}"),
                            metric_tile("🌧️ Hujan", f"{d['mm']} mm/j", f"Peluang {pp_6h}% (6j)"),
                        ],
                    ),
                    ft.Row(
                        spacing=10,
                        controls=[
                            metric_tile("💧 Kelembapan", f"{d['hum']}%", hum_desc),
                            metric_tile("🌡️ Terasa", f"{d['feel']}°C", f"Suhu {d['temp']}° · {d['pres']} hPa"),
                        ],
                    ),
                ],
            )
        )

        # Prakiraan Per Jam (24 Jam ke Depan)
        hr_cards = []
        for idx_h, h in enumerate(d["H"]):
            jam_label = "Sekarang" if idx_h == 0 else f"Jam {h['t']:02d}.00"
            hr_cards.append(
                ft.Container(
                    width=72,
                    bgcolor="#eaf3f4" if idx_h == 0 else "#ffffff",
                    border=ft.Border.all(1.5 if idx_h == 0 else 1, "#0b7a75" if idx_h == 0 else "#d3e2e6"),
                    border_radius=12,
                    padding=ft.Padding.symmetric(vertical=8, horizontal=4),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=2,
                        controls=[
                            ft.Text(jam_label, size=10, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                            ft.Text(wx(h["c"])[1], size=18),
                            ft.Text(f"{h['temp']}°", size=13, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                            ft.Text(f"💧{h['pp']}%", size=10, color="#587681"),
                            ft.Text(
                                f"UV {round(h['uv'])}",
                                size=10,
                                weight=ft.FontWeight.BOLD,
                                color=uvc(h["uv"])[1],
                            ),
                        ],
                    ),
                )
            )

        items.append(
            card_box(
                controls=[
                    ft.Text("Prakiraan per jam (24 jam ke depan)", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                    ft.Row(controls=hr_cards, scroll=ft.ScrollMode.AUTO, spacing=8),
                ]
            )
        )

        # Prakiraan 5 Hari ke Depan
        daily_rows = [
            ft.Text("Prakiraan 5 hari ke depan", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35")
        ]
        for day_item in d.get("D", []):
            _, d_icon = wx(day_item["c"])
            daily_rows.append(
                ft.Container(
                    padding=ft.Padding.symmetric(vertical=6),
                    border=ft.Border.only(top=ft.BorderSide(1, "#eaf3f4")),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Container(
                                width=95,
                                content=ft.Column(
                                    spacing=0,
                                    controls=[
                                        ft.Text(day_item["day"], size=13, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                                        ft.Text(day_item["date"], size=11, color="#587681"),
                                    ],
                                ),
                            ),
                            ft.Row(
                                spacing=6,
                                controls=[
                                    ft.Text(d_icon, size=20),
                                    ft.Text(f"💧{day_item['pp']}%", size=12, color="#0b7a75", weight=ft.FontWeight.W_600),
                                ],
                            ),
                            ft.Text(
                                f"{day_item['tmin']}° / {day_item['tmax']}°",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color="#0f2c35",
                            ),
                        ],
                    ),
                )
            )
        items.append(card_box(controls=daily_rows))

        # Checklist Aksi Adaptasi Hari Ini (Poin-Poin)
        today_str = datetime.date.today().isoformat()
        role_name = next(name for k, _, name in PR if k == pr)
        cb_controls = [
            ft.Text(f"Langkah adaptasi ({role_name})", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35")
        ]

        active_hazards = hl[:3]
        if active_hazards:
            for hz_item in active_hazards:
                k = hz_item["k"]
                cb_controls.append(
                    ft.Text(
                        f"{HZ[k][0]} {HZ[k][1]} ({LV[hz_item['l']][0]}):",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color="#0b7a75",
                    )
                )
                for idx_pt, pt_text in enumerate(AD[k][pr]):
                    key_id = f"{today_str}_{k}_{idx_pt}"
                    cb_controls.append(
                        ft.Checkbox(
                            label=pt_text,
                            value=bool(state["dn"].get(key_id)),
                            active_color="#0b7a75",
                            on_change=lambda e, kid=key_id: toggle_action(kid, e.control.value),
                        )
                    )
        else:
            for idx_pt, pt_text in enumerate(DF[pr]):
                key_id = f"{today_str}_df_{idx_pt}"
                cb_controls.append(
                    ft.Checkbox(
                        label=pt_text,
                        value=bool(state["dn"].get(key_id)),
                        active_color="#0b7a75",
                        on_change=lambda e, kid=key_id: toggle_action(kid, e.control.value),
                    )
                )

        cb_controls.append(ft.Text("Centang langkah yang sudah kamu lakukan hari ini.", size=12, color="#587681"))
        # Checklist hanya untuk lokasimu sendiri; di lokasi lain tidak ada yang perlu dicentang.
        if not state["view"]:
            items.append(card_box(controls=cb_controls))

        return ft.ListView(controls=items, spacing=12, expand=True)

    # ==================== VIEW 1: SIAGA ====================
    def build_siaga():
        d = current_data()
        pr = state["pr"]
        z = calc_hazards(d)
        role_name = next(name for k, _, name in PR if k == pr)

        items = [
            ft.Text("Peringatan dini", size=20, weight=ft.FontWeight.BOLD, color="#0f2c35"),
            ft.Text(
                f"Cuaca & polusi udara di {d['pl']}, dengan saran untuk peran {role_name}.",
                size=12,
                color="#587681",
            ),
        ]

        banner = view_banner()
        if banner:
            items.append(banner)
        # Kontak darurat di urutan teratas: saat genting tidak perlu menggulir.
        items.append(contact_card())

        for x in z:
            n, c, t_col = LV[x["l"]]
            a = TH[x["k"]]
            s = UN[x["k"]]

            card_controls = [
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(
                            f"{HZ[x['k']][0]} {HZ[x['k']][1]}",
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color="#0f2c35",
                        ),
                        ft.Container(
                            bgcolor=c,
                            border_radius=12,
                            padding=ft.Padding.symmetric(horizontal=10, vertical=2),
                            content=ft.Text(n, size=11, weight=ft.FontWeight.BOLD, color=t_col),
                        ),
                    ],
                ),
                ft.Text(x["s"], size=16, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                ft.Text(
                    f"Waspada ≥ {a[0]}{s} · Siaga ≥ {a[1]}{s} · Bahaya ≥ {a[2]}{s}",
                    size=12,
                    color="#587681",
                ),
            ]

            if x["l"] > 0:
                for pt in AD[x["k"]][pr]:
                    card_controls.append(ft.Text(f"• {pt}", size=13, color="#0f2c35"))
            else:
                card_controls.append(ft.Text("• Kondisi aman, belum perlu tindakan khusus.", size=13, color="#587681"))

            items.append(card_box(border_left_color=c, controls=card_controls))

        return ft.ListView(controls=items, spacing=12, expand=True)

    # ==================== VIEW 2: PETA ====================
    def build_peta():
        lat, lon, nama = current_loc()
        page_width = getattr(page, "width", None)
        map_width = max(280, page_width - 28) if isinstance(page_width, (int, float)) else 1200
        map_height = (320 if page_width < 600 else 420) if isinstance(page_width, (int, float)) else 760
        image_width = 1200
        image_height = round(image_width * map_height / map_width)
        url = map_image_url(
            lat,
            lon,
            state["map_zoom"],
            state["map_style"],
            image_width,
            image_height,
        )
        map_key = (
            round(lat, 3),
            round(lon, 3),
            state["map_zoom"],
            state["map_layer"],
            image_width,
            image_height,
        )
        data = current_data()
        aqi_val = data.get("aqi")
        aqi_label, aqi_color = aqi_info(aqi_val) if aqi_val is not None else ("Tidak tersedia", "#587681")
        if aqi_val is None and data.get("aq_error"):
            aqi_label, aqi_color = "Gagal memuat · segarkan", "#d13438"
        pm25 = data.get("pm25")
        pm25_text = f"{pm25:.1f} µg/m³" if pm25 is not None else "—"
        wind = data.get("wind")
        wind_text = f"{wind} km/j" if wind is not None else "—"
        direction = data.get("dir")
        direction_text = f"Arah {direction:.0f}°" if direction is not None else "Arah —"
        gust = data.get("gust")
        gust_text = f"{direction_text} · gust {gust} km/j" if gust is not None else direction_text
        if data.get("demo"):
            data_source = "Simulasi"
        elif data.get("cached"):
            data_source = "Data tersimpan"
        elif state["view"]:
            data_source = "Lokasi hasil pencarian"
        elif state["loc_src"] == "gps":
            data_source = "GPS perangkat"
        elif state["loc_src"] == "ip":
            data_source = "Lokasi jaringan · perkiraan"
        else:
            data_source = "Lokasi default"

        legend_ranges = {
            "wind": [
                ("0–10", "#2b9a57"),
                ("10–20", "#c99400"),
                ("20–40", "#e0700c"),
                (">40", "#d13438"),
            ],
            "rain": [
                ("0", "#dceef5"),
                ("0.1–1", "#49a5e8"),
                ("1–5", "#236bd1"),
                ("5–15", "#7c3dbb"),
                (">15", "#d13438"),
            ],
            "aqi": [
                ("0–50", "#2b9a57"),
                ("51–100", "#c99400"),
                ("101–150", "#e0700c"),
                ("151–200", "#d13438"),
                ("201–300", "#8a3fb5"),
                ("301+", "#7e0023"),
            ],
        }

        controls = [
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Column(
                        expand=True,
                        spacing=2,
                        controls=[
                            ft.Text(
                                f"Peta interaktif · {MAP_STYLES[state['map_style']][0]}",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color="#0f2c35",
                            ),
                            ft.Text(f"Dipusatkan di {nama}", size=12, color="#587681"),
                        ],
                    ),
                    ft.Row(
                        spacing=0,
                        controls=[
                            ft.IconButton(
                                icon=ft.Icons.REMOVE,
                                tooltip="Perkecil peta",
                                on_click=lambda _: set_map_zoom(-1),
                            ),
                            ft.Text(f"{state['map_zoom']}×", size=12, color="#587681"),
                            ft.IconButton(
                                icon=ft.Icons.ADD,
                                tooltip="Perbesar peta",
                                on_click=lambda _: set_map_zoom(1),
                            ),
                        ],
                    ),
                ],
            )
        ]
        banner = view_banner()
        if banner:
            controls.append(banner)
        controls.append(search_block())

        if state["results"]:
            # Daftar hasil menggantikan peta sementara supaya tidak terjepit di layar kecil.
            return ft.Column(controls=controls, spacing=8, expand=True, scroll=ft.ScrollMode.AUTO)

        ensure_map_data(lat, lon, image_width, image_height)
        controls.append(ft.Text("Gaya peta", size=11, weight=ft.FontWeight.BOLD, color="#587681"))
        controls.append(
            ft.Row(
                spacing=6,
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    ft.Chip(
                        label=ft.Text(label, size=12),
                        selected=(key == state["map_style"]),
                        selected_color="#0b7a75",
                        on_select=lambda _, style=key: set_map_style(style),
                    )
                    for key, (label, _) in MAP_STYLES.items()
                ],
            )
        )
        controls.append(ft.Text("Lapisan kondisi", size=11, weight=ft.FontWeight.BOLD, color="#587681"))
        controls.append(
            ft.Row(
                spacing=6,
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    ft.Chip(
                        label=ft.Text(label, size=12),
                        selected=(key == state["map_layer"]),
                        selected_color="#0b7a75",
                        on_select=lambda _, layer=key: set_map_layer(layer),
                    )
                    for key, label in (
                        ("wind", "Angin"),
                        ("rain", "Hujan"),
                        ("aqi", "Polusi udara"),
                    )
                ],
            )
        )
        controls.append(
            ft.Container(
                bgcolor="#ffffff",
                border=ft.Border.all(1, "#d3e2e6"),
                border_radius=14,
                padding=10,
                content=ft.Column(
                    spacing=6,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text(f"Kondisi di {nama}", size=12, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                                ft.Text(data_source, size=10, color="#587681"),
                            ],
                        ),
                        ft.Row(
                            spacing=8,
                            controls=[
                                ft.Column(
                                    expand=True,
                                    spacing=1,
                                    controls=[
                                        ft.Text("ANGIN", size=9, weight=ft.FontWeight.BOLD, color="#587681"),
                                        ft.Text(wind_text, size=15, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                                        ft.Text(gust_text, size=9, color="#587681"),
                                    ],
                                ),
                                ft.Column(
                                    expand=True,
                                    spacing=1,
                                    controls=[
                                        ft.Text("KUALITAS UDARA", size=9, weight=ft.FontWeight.BOLD, color="#587681"),
                                        ft.Text(
                                            f"{aqi_val} AQI" if aqi_val is not None else "— AQI",
                                            size=15,
                                            weight=ft.FontWeight.BOLD,
                                            color=aqi_color,
                                        ),
                                        ft.Text(aqi_label, size=9, color=aqi_color),
                                    ],
                                ),
                                ft.Column(
                                    expand=True,
                                    spacing=1,
                                    controls=[
                                        ft.Text("PM2.5", size=9, weight=ft.FontWeight.BOLD, color="#587681"),
                                        ft.Text(pm25_text, size=15, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                                        ft.Text("partikel halus", size=9, color="#587681"),
                                    ],
                                ),
                            ],
                        ),
                    ],
                ),
            )
        )
        controls.append(
            ft.Text(
                "Aliran angin bergerak · data cuaca dan AQI diperbarui otomatis tiap 10 menit saat peta terbuka.",
                size=10,
                color="#587681",
            )
        )
        controls.append(
            ft.FilledButton(
                content="Buka peta interaktif Windy",
                icon=ft.Icons.OPEN_IN_NEW,
                on_click=lambda _: open_windy_map(),
            )
        )
        controls.append(
            ft.Text(
                "Windy dibuka di tab baru karena situsnya melarang peta ditampilkan di dalam iframe.",
                size=11,
                color="#587681",
            )
        )
        if state["windy_error"]:
            controls.append(ft.Text(state["windy_error"], size=12, color="#d13438"))

        map_layers = [
            ft.Image(
                src=url,
                fit=ft.BoxFit.COVER,
                width=map_width,
                height=map_height,
                error_content=ft.Container(
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text(
                        "Peta dasar gagal dimuat. Periksa koneksi internet lalu coba lagi.",
                        color="#0f2c35",
                        text_align=ft.TextAlign.CENTER,
                    ),
                ),
            )
        ]
        state["wind_waves"] = []
        state["aqi_pulses"] = []
        if state["map_points_key"] == map_key and state["map_points"]:
            selected_aqi = next(
                (point["value"] for point in state["map_points"] if point.get("is_selected")),
                None,
            )
            if (
                state["map_layer"] == "aqi"
                and selected_aqi is not None
                and selected_aqi >= TH["aqi"][2]
            ):
                map_layers.append(
                    ft.Container(
                        width=map_width,
                        height=map_height,
                        bgcolor="#d13438",
                        opacity=0.2,
                    )
                )
            overlay_controls, state["wind_waves"], state["aqi_pulses"] = weather_map_overlay_controls(
                state["map_points"],
                state["map_layer"],
                map_width,
                map_height,
            )
            map_layers.extend(overlay_controls)

        controls.append(
            ft.Container(
                width=map_width,
                height=map_height,
                border=ft.Border.all(1, "#d3e2e6"),
                border_radius=16,
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.InteractiveViewer(
                    content=ft.Stack(
                        controls=map_layers,
                        fit=ft.StackFit.EXPAND,
                        width=map_width,
                        height=map_height,
                    ),
                    pan_enabled=True,
                    scale_enabled=True,
                    trackpad_scroll_causes_scale=True,
                    min_scale=1,
                    max_scale=4,
                    expand=True,
                ),
            )
        )
        controls.append(
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text(
                        {
                            "wind": "Angin 10 m · km/jam · gelombang bergerak di lokasi terpilih",
                            "rain": "Curah hujan saat ini · mm",
                            "aqi": "Latar merah jika AQI terpilih ≥151; warna titik mengikuti kategori US AQI",
                        }[state["map_layer"]],
                        size=13,
                        color="#587681",
                        expand=True,
                    ),
                    ft.IconButton(
                        icon=ft.Icons.REFRESH,
                        tooltip="Segarkan data dan peta",
                        on_click=lambda _: refresh_map(),
                    ),
                ],
            )
        )
        controls.append(
            ft.Row(
                spacing=8,
                scroll=ft.ScrollMode.AUTO,
                controls=[
                    ft.Row(
                        spacing=4,
                        controls=[
                            ft.Container(
                                width=10,
                                height=10,
                                bgcolor=color,
                                border_radius=5,
                            ),
                            ft.Text(label, size=12, color="#587681"),
                        ],
                    )
                    for label, color in legend_ranges[state["map_layer"]]
                ],
            )
        )
        if state["map_loading_key"] == map_key:
            controls.append(ft.Text("Memuat lapisan cuaca...", size=12, color="#587681"))
        elif state["map_error_key"] == map_key:
            controls.append(ft.Text(state["map_error"], size=12, color="#d13438"))
        controls.append(
            ft.Text(
                "Peta dasar: Esri dan kontributor data. Angin, hujan & kualitas udara: Open-Meteo.",
                size=11,
                color="#587681",
            )
        )

        return ft.Column(controls=controls, spacing=8, expand=True, scroll=ft.ScrollMode.AUTO)

    # ==================== VIEW 3: BELAJAR ====================
    def build_belajar():
        topics = [
            {
                "title": "🌡️ Gelombang panas",
                "expanded": True,
                "intro": "Panas berlebih membuat tubuh bekerja lebih keras untuk menjaga suhu. Risiko dipengaruhi suhu, kelembapan, paparan matahari, aktivitas fisik, kondisi kesehatan, serta kemampuan mendinginkan rumah.",
                "fact": "WHO menyebut suhu yang terasa saat berada di bawah matahari dapat 10–15°C lebih tinggi daripada di tempat teduh. Anak-anak, lansia, ibu hamil, pekerja luar ruang, dan orang dengan penyakit jantung, paru, atau ginjal perlu perhatian lebih.",
                "steps": [
                    ("Atur waktu dan tempat beraktivitas", "Kurangi pekerjaan berat pada jam terpanas. Jika memungkinkan, pilih pagi atau sore, sering beristirahat, dan cari tempat teduh. Di rumah, tutup tirai saat matahari terik dan buka jendela saat udara luar lebih sejuk."),
                    ("Minum dan bantu tubuh mendingin", "Minum air secara berkala dan gunakan pakaian longgar yang ringan. Mandi sejuk atau basahi kulit dengan kain lembap dapat membantu. Kebutuhan cairan setiap orang berbeda; ikuti petunjuk tenaga kesehatan bila memiliki pembatasan cairan atau kondisi medis."),
                    ("Kenali gejala dan periksa orang rentan", "Kram, keringat berlebihan, pusing, sakit kepala, lemas, mual, atau napas terasa pendek dapat menjadi tanda tubuh kepanasan. Hentikan aktivitas dan pindah ke tempat sejuk. Kebingungan, pingsan, atau kejang adalah keadaan gawat—segera cari bantuan medis."),
                ],
                "sources": [
                    ("WHO — Heat and health", "https://www.who.int/news-room/fact-sheets/detail/climate-change-heat-and-health"),
                    ("CDC — About Heat and Your Health", "https://www.cdc.gov/heat-health/about/index.html"),
                ],
            },
            {
                "title": "😷 Polusi udara & kabut asap",
                "expanded": False,
                "intro": "Polutan seperti partikel halus dapat masuk jauh ke saluran pernapasan dan memperburuk gangguan pernapasan maupun jantung. Risiko meningkat saat paparan tinggi atau berlangsung lama.",
                "fact": "Aplikasi ini memakai US AQI dari Open-Meteo, bukan Indeks Standar Pencemar Udara (ISPU) Indonesia. Kategori US AQI: 0–50 baik; 51–100 sedang; 101–150 tidak sehat bagi kelompok sensitif; 151–200 tidak sehat; 201–300 sangat tidak sehat; 301+ berbahaya.",
                "steps": [
                    ("Periksa AQI sebelum beraktivitas", "Lihat angka, kategori, dan waktu pembaruan—jangan hanya mengandalkan warna. Anak-anak, lansia, ibu hamil, pekerja luar ruang, serta orang dengan asma atau penyakit jantung dan paru sebaiknya lebih berhati-hati saat nilainya meningkat."),
                    ("Kurangi paparan saat kualitas memburuk", "Saat AQI tinggi, kurangi durasi dan intensitas olahraga di luar ruang; pindahkan kegiatan ke dalam bila memungkinkan. Ikuti imbauan kesehatan setempat, terutama untuk kategori tidak sehat dan lebih tinggi."),
                    ("Kurangi sumber polusi di sekitar rumah", "Jangan membakar sampah atau sisa tanaman secara terbuka. Bila udara luar berasap, kurangi udara luar yang masuk selama kondisi di dalam tetap lebih bersih dan aman; kembali lakukan ventilasi ketika kualitas udara membaik."),
                ],
                "sources": [
                    ("U.S. EPA AirNow — AQI Basics", "https://www.airnow.gov/aqi/aqi-basics/"),
                    ("WHO — Ambient (outdoor) air pollution", "https://www.who.int/news-room/fact-sheets/detail/ambient-(outdoor)-air-quality-and-health"),
                ],
            },
            {
                "title": "🌧️ Banjir & hujan ekstrem",
                "expanded": False,
                "intro": "Hujan lebat dapat menyebabkan genangan atau banjir dengan cepat, memutus jalan, merusak rumah, dan membawa arus serta benda berbahaya. Pantau peringatan setempat dan rencanakan tindakan sebelum air naik.",
                "fact": "Panduan keselamatan Ready.gov mencatat sekitar 15 cm air yang bergerak dapat menjatuhkan seseorang, sementara sekitar 30 cm dapat menghanyutkan kendaraan. Angka ini adalah contoh bahaya arus, bukan batas aman untuk menyeberang.",
                "steps": [
                    ("Siapkan rute dan pantau peringatan", "Ketahui jalur evakuasi dan tempat yang lebih tinggi. Pantau prakiraan serta peringatan dini BMKG dan instruksi BPBD/pemerintah setempat; waktu dan dampak hujan berbeda menurut lokasi."),
                    ("Lindungi keluarga dan barang penting", "Simpan obat rutin, dokumen, baterai, air minum, dan kebutuhan dasar dalam tas yang mudah dibawa serta wadah kedap air. Membersihkan selokan dapat membantu aliran lokal, tetapi tidak menjamin rumah bebas banjir."),
                    ("Jangan menerobos air banjir", "Jika diminta mengungsi, segera ikuti petugas dan menuju lokasi aman. Jangan berjalan, berenang, atau mengemudi melewati air banjir—kedalaman, arus, lubang, kontaminasi, dan kabel listrik bisa tidak terlihat. Kembali ke rumah hanya setelah dinyatakan aman."),
                ],
                "sources": [
                    ("Ready.gov — Floods", "https://www.ready.gov/floods"),
                    ("BMKG — Prakiraan Cuaca", "https://www.bmkg.go.id/cuaca/prakiraan-cuaca"),
                ],
            },
            {
                "title": "🌾 Kekeringan & gagal panen",
                "expanded": False,
                "intro": "Kekeringan biasanya berkembang perlahan ketika hujan kurang dalam waktu lama. Kekurangan air dapat menekan pertumbuhan tanaman, mengurangi hasil panen, dan mengganggu ketersediaan air rumah tangga.",
                "fact": "FAO menyatakan sektor pertanian dapat menyerap hingga 80% dari dampak langsung kekeringan secara global. Angka tersebut merupakan estimasi global, bukan angka khusus untuk Indonesia atau satu jenis tanaman.",
                "steps": [
                    ("Sesuaikan kalender tanam", "Gunakan prediksi awal dan sifat musim BMKG sebagai salah satu bahan perencanaan. Cocokkan dengan kondisi sumber air, jenis tanah, dan informasi penyuluh setempat; prakiraan musim bukan jaminan hujan pada tanggal tertentu."),
                    ("Hemat dan simpan air", "Periksa kebocoran saluran, atur penyiraman agar tepat sasaran, dan tampung air hujan bila sarana serta kualitas airnya memadai. Mulsa organik dapat membantu menutup permukaan tanah dan mengurangi penguapan; sesuaikan cara dan bahan dengan tanaman setempat."),
                    ("Kurangi risiko pada tanaman", "Pilih varietas yang sesuai kondisi lokal berdasarkan rekomendasi penyuluh atau dinas pertanian. Pantau kelembapan tanah dan kondisi tanaman sejak dini agar jadwal tanam, irigasi, atau langkah perlindungan dapat disesuaikan sebelum stres air bertambah."),
                ],
                "sources": [
                    ("FAO — Drought", "https://www.fao.org/land-water/water/drought/en/"),
                    ("BMKG — Prediksi Musim", "https://www.bmkg.go.id/iklim/prediksi-musim"),
                ],
            },
            {
                "title": "🌊 Cuaca ekstrem di laut",
                "expanded": False,
                "intro": "Angin, gelombang, arus, dan perubahan cuaca dapat membuat perjalanan laut berbahaya. Kondisi aman bergantung pada rute, ukuran dan kemampuan kapal, muatan, serta pengalaman awak.",
                "fact": "Layanan maritim BMKG menyediakan informasi seperti kecepatan/arah angin, tinggi gelombang signifikan, arus laut, dan periode gelombang. Tidak ada satu angka tinggi gelombang yang aman untuk semua kapal.",
                "steps": [
                    ("Cek prakiraan sepanjang rute", "Sebelum berangkat, periksa prakiraan maritim BMKG untuk wilayah dan waktu perjalanan—bukan hanya cuaca di pelabuhan. Perhatikan tinggi gelombang, angin, arus, dan peringatan; kondisi dapat berubah selama perjalanan."),
                    ("Buat rencana perjalanan", "Beri tahu keluarga atau petugas darat tentang rute, jumlah orang, waktu berangkat, dan perkiraan kembali. Bawa alat komunikasi yang terlindung dari air serta sumber daya cadangan, dan sepakati cara meminta bantuan."),
                    ("Utamakan perlengkapan dan keputusan aman", "Pastikan setiap orang memiliki jaket pelampung yang sesuai dan mudah dijangkau. Tunda keberangkatan jika ada peringatan resmi atau kondisi melampaui kemampuan kapal/awak; ikuti arahan syahbandar dan petugas setempat."),
                ],
                "sources": [
                    ("BMKG Maritim", "https://maritim.bmkg.go.id/"),
                    ("BMKG INAWIS — Informasi Cuaca untuk Pelayaran", "https://maritim.bmkg.go.id/inawis"),
                ],
            },
        ]

        panels = []
        for topic in topics:
            detail_controls = [
                ft.Text(
                    topic["intro"],
                    size=14,
                    color="#0f2c35",
                    text_align=ft.TextAlign.LEFT,
                ),
                ft.Container(
                    bgcolor="#eef7f6",
                    border=ft.Border.all(1, "#d3e2e6"),
                    border_radius=10,
                    padding=12,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                        spacing=4,
                        controls=[
                            ft.Text("FAKTA & DATA", size=12, weight=ft.FontWeight.BOLD, color="#0b7a75"),
                            ft.Text(
                                topic["fact"],
                                size=13,
                                color="#0f2c35",
                                text_align=ft.TextAlign.LEFT,
                            ),
                        ],
                    ),
                ),
                ft.Text(
                    "Langkah yang bisa dilakukan",
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color="#0f2c35",
                    text_align=ft.TextAlign.LEFT,
                ),
            ]
            for step_title, explanation in topic["steps"]:
                detail_controls.append(
                    ft.Container(
                        padding=10,
                        border=ft.Border.all(1, "#d3e2e6"),
                        border_radius=10,
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                            spacing=4,
                            controls=[
                                ft.Text(
                                    step_title,
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color="#0f2c35",
                                    text_align=ft.TextAlign.LEFT,
                                ),
                                ft.Text(
                                    explanation,
                                    size=13,
                                    color="#0f2c35",
                                    text_align=ft.TextAlign.LEFT,
                                ),
                            ],
                        ),
                    )
                )
            detail_controls.append(
                ft.Text(
                    "Sumber informasi (ketuk untuk membuka):",
                    size=13,
                    weight=ft.FontWeight.BOLD,
                    color="#0f2c35",
                    text_align=ft.TextAlign.LEFT,
                )
            )
            for source_title, source_url in topic["sources"]:
                detail_controls.append(
                    ft.Text(
                        spans=[ft.TextSpan(text=f"• {source_title}", url=source_url)],
                        size=12,
                        color="#0b7a75",
                        text_align=ft.TextAlign.LEFT,
                    )
                )

            panels.append(
                ft.ExpansionPanel(
                    header=ft.ListTile(
                        title=ft.Text(
                            topic["title"],
                            weight=ft.FontWeight.BOLD,
                            size=18,
                            text_align=ft.TextAlign.LEFT,
                        )
                    ),
                    content=ft.Container(
                        padding=ft.Padding.only(left=16, right=16, bottom=14),
                        content=ft.Column(
                            controls=detail_controls,
                            spacing=10,
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                        ),
                    ),
                    expanded=topic["expanded"],
                    bgcolor="#ffffff",
                )
            )

        items = [
            ft.Text("Adaptasi 101", size=20, weight=ft.FontWeight.BOLD, color="#0f2c35"),
            ft.Text(
                "Buka tiap topik untuk melihat penjelasan, langkah praktis, data penting, dan sumber resmi.",
                size=13,
                color="#587681",
                text_align=ft.TextAlign.LEFT,
            ),
            ft.ExpansionPanelList(
                controls=panels,
                elevation=0,
                divider_color="#d3e2e6",
            ),
            ft.Text(
                "Materi ini bersifat edukasi umum, bukan pengganti saran medis atau peringatan resmi. "
                "Ikuti petunjuk BMKG, BPBD, tenaga kesehatan, dan otoritas setempat.",
                size=12,
                color="#587681",
                text_align=ft.TextAlign.LEFT,
            ),
        ]

        return ft.ListView(controls=items, spacing=12, expand=True)

    # ==================== VIEW 4: PROFIL ====================
    def build_profil():
        items = [
            ft.Text("Profil & dampak", size=20, weight=ft.FontWeight.BOLD, color="#0f2c35"),
            card_box(
                controls=[
                    ft.Text("Tanpa login, langsung pakai", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                    ft.Text(
                        "Petani, nelayan, lansia, dan warga di area minim sinyal bisa memakainya tanpa mendaftar.",
                        size=13,
                        color="#0f2c35",
                    ),
                ]
            ),
            card_box(
                controls=[
                    ft.Text("Dampakmu", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                    ft.Text(
                        f"{len(state['dn'])} langkah adaptasi sudah kamu selesaikan.",
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color="#0b7a75",
                    ),
                ]
            ),
            card_box(
                controls=[
                    ft.Text("Selaras dengan SDG 13", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                    ft.Text(
                        "• 13.1 Memperkuat ketahanan dan kapasitas adaptasi terhadap bahaya iklim → peringatan dini cuaca & polusi sesuai peran.\n• 13.3 Meningkatkan pendidikan dan kesadaran → modul Belajar.",
                        size=13,
                        color="#0f2c35",
                    ),
                ]
            ),
            card_box(
                controls=[
                    ft.Text("Sumber & metode", size=14, weight=ft.FontWeight.BOLD, color="#0f2c35"),
                    ft.Text(
                        "Data cuaca & kualitas udara: Open-Meteo Weather & Air Quality API. Pencarian lokasi: Open-Meteo Geocoding API. Peta atmosfer: Windy.com. Ambang UV mengacu WHO, angin pada skala Beaufort, hujan pada intensitas BMKG, dan polusi pada standar US AQI.",
                        size=12,
                        color="#587681",
                    ),
                ]
            ),
        ]
        return ft.ListView(controls=items, spacing=12, expand=True)

    def render():
        builders = [build_beranda, build_siaga, build_peta, build_belajar, build_profil]
        body_container.content = builders[state["tab"]]()
        page.update()

    def on_nav_change(e):
        state["tab"] = e.control.selected_index
        render()

    def on_disconnect(_):
        state["running"] = False

    page.on_disconnect = on_disconnect

    page.navigation_bar = ft.NavigationBar(
        bgcolor="#ffffff",
        indicator_color="#d3e2e6",
        selected_index=0,
        on_change=on_nav_change,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME_OUTLINED, selected_icon=ft.Icons.HOME, label="Beranda"),
            ft.NavigationBarDestination(icon=ft.Icons.WARNING_AMBER_OUTLINED, selected_icon=ft.Icons.WARNING, label="Siaga"),
            ft.NavigationBarDestination(icon=ft.Icons.MAP_OUTLINED, selected_icon=ft.Icons.MAP, label="Peta"),
            ft.NavigationBarDestination(icon=ft.Icons.MENU_BOOK_OUTLINED, selected_icon=ft.Icons.MENU_BOOK, label="Belajar"),
            ft.NavigationBarDestination(icon=ft.Icons.PERSON_OUTLINE, selected_icon=ft.Icons.PERSON, label="Profil"),
        ],
    )

    page.add(ft.SafeArea(body_container, expand=True))
    render()
    start_lifetime_clock()
    use_gps_location()


if __name__ == "__main__":
    # Browser mode lets the Windy map open in a separate tab on Windows.
    app_view = ft.AppView.WEB_BROWSER if sys.platform == "win32" and hasattr(ft, "AppView") else None
    if hasattr(ft, "run"):
        if app_view is None:
            ft.run(main)
        else:
            ft.run(main, view=app_view)
    else:
        if app_view is None:
            ft.app(target=main)
        else:
            ft.app(target=main, view=app_view)