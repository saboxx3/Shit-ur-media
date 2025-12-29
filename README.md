<p align="center">
  <img src="screenshots/normal_mode.png" alt="SHIT UR MEDIA" width="700">
</p>

<h1 align="center">💩 SHIT UR MEDIA</h1>

<p align="center">
  <strong>🇹🇷 Türkçe | 🇬🇧 English</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white" alt="FFmpeg">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3">
</p>

<p align="center">
  <em>Videoları çöp kaliteye dönüştür! / Turn your videos into trash quality!</em>
</p>

---

## 📸 Ekran Görüntüleri / Screenshots

### 🎬 Normal Mod / Normal Mode
<p align="center">
  <img src="screenshots/normal_mode.png" alt="Normal Mode" width="700">
</p>

### 💀 EXTREME MOD (KAOS MODU / CHAOS MODE)
<p align="center">
  <img src="screenshots/extreme_mode.png" alt="Extreme Mode" width="700">
</p>

### ⚙️ Kontroller / Controls
<p align="center">
  <img src="screenshots/controls.png" alt="Controls" width="700">
</p>

---

# 🇹🇷 Türkçe

## 📖 Nedir?

**SHIT UR MEDIA**, videolarınızı kasıtlı olarak düşük kaliteye dönüştüren bir web uygulamasıdır. Shitpost, meme ve ironic içerik oluşturmak için mükemmel!

### ✨ Özellikler

| Özellik | Açıklama |
|---------|----------|
| 🎬 **Normal Mod** | Klasik düşük kalite meme efektleri |
| 💀 **EXTREME MOD** | Tam kaos! Glitch, earrape, renk bozulması |
| 🎞️ **FPS Ayarı** | 1-30 FPS arası (PowerPoint seviyesi!) |
| 📐 **Çözünürlük** | %5 - %100 arası ölçekleme |
| 📹 **Video Bitrate** | 10-2000 kbps arası |
| 🔊 **Ses Bitrate** | 8-192 kbps arası |
| 🔥 **Deep Fry** | Aşırı kontrast ve saturasyon |
| 🔈 **Bass Boost** | Düşük frekansları patlatır |
| 💀 **Earrape** | Ses distorsiyonu (kulak patlatma) |
| ⚡ **Rastgele Hız** | Video hızını rastgele değiştirir |

### 🚀 Kurulum

#### Gereksinimler
- Python 3.8+
- FFmpeg (PATH'e eklenmiş olmalı)

#### FFmpeg Kurulumu (Windows)
```powershell
# Winget ile
winget install FFmpeg

# veya Chocolatey ile
choco install ffmpeg

# veya manuel olarak https://www.gyan.dev/ffmpeg/builds/ adresinden indirin
```

#### Çalıştırma
```bash
# Repoyu klonla
git clone https://github.com/yourusername/shit-ur-media.git
cd shit-ur-media

# Sunucuyu başlat
python server.py
```

Tarayıcıda açın: **http://localhost:8080**

### 💡 Kullanım

1. **🎬 Mod Seç**: Normal veya EXTREME mod seçin
2. **📁 Video Yükle**: Sürükle-bırak veya tıkla
3. **⚙️ Ayarları Yap**: FPS, çözünürlük, bitrate vs.
4. **✨ Efektleri Seç**: Deep Fry, Bass Boost, Earrape...
5. **💩 SHIT IT!**: Butona bas ve bekle
6. **📥 İndir**: Bozulmuş videoyu indir!

---

# 🇬🇧 English

## 📖 What is it?

**SHIT UR MEDIA** is a web application that intentionally degrades your videos to low quality. Perfect for creating shitposts, memes, and ironic content!

### ✨ Features

| Feature | Description |
|---------|-------------|
| 🎬 **Normal Mode** | Classic low-quality meme effects |
| 💀 **EXTREME MODE** | Full chaos! Glitch, earrape, color corruption |
| 🎞️ **FPS Control** | 1-30 FPS range (PowerPoint level!) |
| 📐 **Resolution** | 5% - 100% scaling |
| 📹 **Video Bitrate** | 10-2000 kbps range |
| 🔊 **Audio Bitrate** | 8-192 kbps range |
| 🔥 **Deep Fry** | Extreme contrast and saturation |
| 🔈 **Bass Boost** | Boosts low frequencies |
| 💀 **Earrape** | Audio distortion (ear destroyer) |
| ⚡ **Random Speed** | Randomly changes video speed |

### 🚀 Installation

#### Requirements
- Python 3.8+
- FFmpeg (must be in PATH)

#### FFmpeg Installation (Windows)
```powershell
# Using Winget
winget install FFmpeg

# or using Chocolatey
choco install ffmpeg

# or download manually from https://www.gyan.dev/ffmpeg/builds/
```

#### Running
```bash
# Clone the repo
git clone https://github.com/yourusername/shit-ur-media.git
cd shit-ur-media

# Start the server
python server.py
```

Open in browser: **http://localhost:8080**

### 💡 Usage

1. **🎬 Select Mode**: Choose Normal or EXTREME mode
2. **📁 Upload Video**: Drag & drop or click to upload
3. **⚙️ Adjust Settings**: FPS, resolution, bitrate, etc.
4. **✨ Select Effects**: Deep Fry, Bass Boost, Earrape...
5. **💩 SHIT IT!**: Press the button and wait
6. **📥 Download**: Download your corrupted video!

---

## 🛠️ Teknik Detaylar / Technical Details

### Mimari / Architecture

```
shit-ur-media/
├── server.py          # Python HTTP server + FFmpeg işleme
├── index.html         # Ana sayfa
├── styles.css         # CSS stilleri (kaos animasyonları dahil!)
├── app.js             # JavaScript mantığı
├── uploads/           # Geçici yükleme klasörü
├── output/            # İşlenmiş videolar
└── screenshots/       # README görselleri
```

### FFmpeg Filtreleri / FFmpeg Filters

#### Normal Mod
```
scale, fps, eq (contrast/saturation/brightness)
```

#### EXTREME MOD
```
scale, fps, eq, noise, hue, curves
+ audio: volume, acompressor, equalizer
```

### API Endpoint

```http
POST /process
Content-Type: multipart/form-data

Form Data:
- video: Video dosyası / Video file
- settings: JSON ayarları / JSON settings
```

#### Settings JSON
```json
{
  "mode": "normal" | "extreme",
  "fps": 1-30,
  "resolution": 5-100,
  "bitrate": 10-2000,
  "audioBitrate": 8-192,
  "deepFry": true | false,
  "bassBoost": true | false,
  "earrape": true | false,
  "speedChange": true | false,
  "chaosLevel": 1-100
}
```

---

## 🎨 Tasarım / Design

- **Glassmorphism** kartlar
- **Animasyonlu blob** arka plan
- **Rainbow/Chaos** renk döngüleri (Extreme mod)
- **Glitch** efektleri
- **Micro-animasyonlar**
- **Responsive** tasarım

---

## ⚠️ Uyarılar / Warnings

> 🔊 **EARRAPE UYARISI**: Extreme mod ses efektleri çok yüksek olabilir. Kulaklık kullanmadan önce sesi kısın!
>
> 🔊 **EARRAPE WARNING**: Extreme mode audio effects can be very loud. Lower your volume before using headphones!

---

## 📝 Lisans / License

MIT License - İstediğiniz gibi kullanın! / Use however you want!

---

## 🤝 Katkıda Bulunun / Contributing

Pull request'ler kabul edilir! / Pull requests are welcome!

1. Fork'layın / Fork the repo
2. Branch oluşturun / Create a branch (`git checkout -b feature/amazing`)
3. Commit'leyin / Commit changes (`git commit -m 'Add amazing feature'`)
4. Push'layın / Push (`git push origin feature/amazing`)
5. PR açın / Open a PR

---

<p align="center">
  <strong>Made with 💩 and FFmpeg</strong>
</p>

<p align="center">
  <em>Videoları bozmanın en güzel yolu! / The best way to corrupt videos!</em>
</p>
