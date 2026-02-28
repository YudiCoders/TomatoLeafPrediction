# 🚀 RAILWAY DEPLOYMENT - Quick Start Guide

Repository Anda: https://github.com/cudid/Tomato-Disease-Predictor
Status: ✅ Ready to deploy!

---

## 📝 LANGKAH 1: Login ke Railway

1. Buka browser Anda
2. Pergi ke: **https://railway.app**
3. Click tombol **"Login"** (pojok kanan atas)
4. Pilih **"Login with GitHub"**
5. Authorize Railway untuk akses GitHub Anda (jika diminta)
6. Anda akan masuk ke Railway dashboard

---

## 📝 LANGKAH 2: Create New Project

Di Railway Dashboard:

1. Click tombol **"New Project"** (warna ungu/biru besar)
2. Pilih **"Deploy from GitHub repo"**
3. Anda akan lihat list repository GitHub Anda
4. **Cari dan click**: `Tomato-Disease-Predictor`
5. Railway langsung mulai deployment!

---

## 📝 LANGKAH 3: Monitor Deployment

Railway akan otomatis:

**Phase 1: Building** (1-2 menit)
- Installing Python 3.10.12
- Installing dependencies (Flask, TensorFlow, dll)
- Logs akan tampil:
  ```
  Installing requirements.txt
  Collecting Flask>=2.3.0
  Collecting tensorflow>=2.13.0
  ...
  ```

**Phase 2: Deploying** (30 detik - 1 menit)
- Starting gunicorn
- Loading model
- Logs akan tampil:
  ```
  Loading model...
  ✅ Model loaded successfully!
  [INFO] Listening at: http://0.0.0.0:XXXX
  ```

**Phase 3: Active** ✅
- Status berubah jadi "Active" dengan dot hijau
- Aplikasi sudah running!

---

## 📝 LANGKAH 4: Generate Public URL

Sekarang aplikasi sudah running, tapi belum punya URL public.

1. Di halaman project Railway, click tab **"Settings"** (⚙️)
2. Scroll ke bagian **"Networking"**
3. Click button **"Generate Domain"**
4. Railway akan generate URL seperti:
   ```
   https://tomato-disease-predictor-production-XXXX.up.railway.app
   ```
5. **COPY URL INI!** Ini adalah URL public aplikasi Anda

---

## 📝 LANGKAH 5: Test Aplikasi! 🎉

1. Buka URL yang baru di-generate
2. Anda akan lihat halaman **"🍅 Tomato Disease Predictor"**
3. Test fitur:
   - Upload gambar daun tomat
   - Click "Predict Disease"
   - Lihat hasil prediksi

**✅ SUKSES!** Aplikasi Anda sudah LIVE di internet!

---

## 🔍 Cek Logs (Jika Ada Masalah)

Jika aplikasi tidak jalan:

1. Click tab **"Deployments"**
2. Click deployment yang active (paling atas)
3. Lihat logs untuk error messages

**Common logs yang NORMAL**:
```
Loading model...
✅ Model loaded successfully!
[INFO] Listening at: http://0.0.0.0:XXXX
```

**Error logs** (jika ada):
- `MemoryError` → Model terlalu besar, coba pakai tensorflow-cpu
- `ModuleNotFoundError` → Ada dependency yang kurang
- `Port binding error` → Sudah fixed di code kita

---

## 💡 Tips

### Auto-Deploy on Git Push:
Setelah setup, setiap kali Anda push ke GitHub:
```bash
git add .
git commit -m "Update something"
git push
```
Railway otomatis deploy ulang! 🚀

### Check Resource Usage:
- Tab **"Metrics"** → Lihat CPU, RAM usage
- Free tier: 512MB RAM (cukup untuk app ini)

### Redeploy Manual:
- Tab "Deployments" → Click "Redeploy"

---

## 🆘 Troubleshooting

### "Build Failed" Error?

**Cek logs**, biasanya:
1. TensorFlow installation error → Update requirements.txt:
   ```
   tensorflow-cpu==2.15.0
   ```
2. Memory error → Tunggu beberapa menit, Railway retry otomatis

### "Application Error" saat buka URL?

1. Cek tab "Deployments" → Status harus "Active" (hijau)
2. Cek logs untuk error
3. Pastikan PORT sudah di-set di code (✅ sudah fixed!)

### Domain belum generate?

- Make sure deployment status = "Active"
- Refresh page Railway
- Try generate domain lagi

---

## ✅ CHECKLIST

Setelah semua langkah:

- [ ] Login to Railway ✓
- [ ] Deploy from GitHub ✓
- [ ] Deployment status = "Active" (hijau) ✓
- [ ] Domain generated ✓
- [ ] URL bisa dibuka ✓
- [ ] Upload test image works ✓
- [ ] Prediction works ✓

---

## 🎉 SELESAI!

Aplikasi Anda sekarang:
- ✅ Live 24/7 di internet
- ✅ Bisa diakses siapa saja
- ✅ HTTPS otomatis (SSL enabled)
- ✅ Auto-deploy on git push

**URL Example**: 
https://tomato-disease-predictor-production-XXXX.up.railway.app

Share URL ini ke siapa saja! 🚀

---

## 📱 Expected Result

Ketika orang buka URL Anda, mereka akan lihat:
1. Halaman dengan judul "🍅 Tomato Disease Predictor"
2. Gradient background merah-orange (tomato theme)
3. Button "📁 Upload Image" dan "📸 Take Photo"
4. Upload area dengan drag-and-drop

---

## 💰 Railway Free Tier Info

- $5 credit per bulan
- ~500 jam runtime (lebih dari 20 hari 24/7)
- Reset setiap bulan
- **Tidak perlu credit card!**

---

Need help? Review RAILWAY_DEPLOYMENT.md untuk detail lengkap!
