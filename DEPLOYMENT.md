# 🚀 Deployment Guide: Render & Railway

Panduan lengkap untuk deploy aplikasi **Tomato Disease Predictor** ke Render dan Railway.

---

## 📋 Prerequisite

Sebelum deploy, pastikan Anda sudah:
- ✅ Punya akun GitHub
- ✅ Code sudah di-push ke GitHub repository
- ✅ Punya akun di [Render.com](https://render.com) (gratis)
- ✅ Punya akun di [Railway.app](https://railway.app) (gratis)

---

## 🎯 Option 1: Deploy ke Render (Recommended)

### Step 1: Push Code ke GitHub

```bash
# Jika belum init git
git init

# Add semua files
git add .

# Commit
git commit -m "Setup deployment configuration"

# Add remote dan push (ganti dengan repo Anda)
git remote add origin https://github.com/username/tomato-disease-predictor.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy di Render

1. **Login ke Render**: Buka [render.com](https://render.com) dan login
2. **New Web Service**: Click tombol "New +" → "Web Service"
3. **Connect Repository**: 
   - Connect GitHub account Anda
   - Pilih repository aplikasi ini
4. **Configure Service**:
   - **Name**: `tomato-disease-predictor` (atau nama lain)
   - **Region**: Pilih yang terdekat (Singapore untuk Indonesia)
   - **Branch**: `main`
   - **Runtime**: Render auto-detect Python
   - **Build Command**: `pip install -r requirements.txt` (sudah auto dari render.yaml)
   - **Start Command**: `gunicorn app:app` (sudah auto dari render.yaml)
5. **Select Plan**: 
   - Pilih **Free** (cukup untuk testing/demo)
6. **Create Web Service**: Click tombol biru
7. **Wait for Deployment**: 
   - Initial deployment bisa 3-5 menit
   - Tunggu sampai status jadi "Live" (hijau)

### Step 3: Test Aplikasi

Setelah deploy selesai:
1. Render akan kasih URL seperti: `https://tomato-disease-predictor-xxxx.onrender.com`
2. Buka URL tersebut
3. Test upload gambar daun tomat
4. Verify prediction bekerja!

---

## 🎯 Option 2: Deploy ke Railway

### Step 1: Push Code ke GitHub
(Same as Render Step 1)

### Step 2: Deploy di Railway

1. **Login ke Railway**: Buka [railway.app](https://railway.app) dan login dengan GitHub
2. **New Project**: Click "New Project"
3. **Deploy from GitHub**:
   - Click "Deploy from GitHub repo"
   - Pilih repository Anda
4. **Configure**:
   - Railway akan auto-detect Python dan Procfile
   - Tidak perlu konfigurasi manual!
5. **Wait for Deployment**:
   - Deployment biasanya 2-3 menit
   - Lihat logs untuk progress

### Step 3: Generate Domain

1. Di Railway dashboard, click tab **Settings**
2. Scroll ke **Networking**
3. Click **Generate Domain**
4. Railway akan kasih URL seperti: `https://your-app.up.railway.app`

### Step 4: Test Aplikasi
Test dengan cara yang sama seperti Render!

---

## 🔧 Troubleshooting

### Issue 1: Build Failed - TensorFlow Installation

**Error**: `ERROR: Could not find a version that satisfies the requirement tensorflow`

**Solution**:
```bash
# Update requirements.txt dengan versi spesifik
# Ganti tensorflow>=2.13.0 dengan tensorflow-cpu (lebih ringan)
```

Atau edit `requirements.txt`:
```
tensorflow-cpu>=2.13.0
```

### Issue 2: Application Error - Port Binding

**Error**: `Application failed to respond`

**Cause**: App tidak menggunakan PORT environment variable

**Solution**: Sudah fixed! `app.py` sudah di-update untuk baca `PORT` dari environment.

### Issue 3: 503 Service Unavailable (Render)

**Cause**: Render free tier sleep after 15 minutes inactivity

**Solution**: 
- First request akan lambat (wake up time ~30 detik)
- Subsequent requests akan cepat
- Untuk keep-alive 24/7: upgrade ke paid plan ($7/month)

### Issue 4: Out of Memory

**Error**: `MemoryError` atau `Killed`

**Cause**: Model + TensorFlow butuh ~500MB RAM, free tier: 512MB

**Solution**:
- Sudah optimal! Procfile menggunakan 1 worker
- Jika masih error: upgrade ke paid plan
- Alternative: gunakan `tensorflow-cpu` (lebih ringan)

### Issue 5: Timeout on Prediction

**Error**: `504 Gateway Timeout`

**Cause**: Prediction terlalu lama (>30 detik)

**Solution**: Sudah fixed! Procfile set `--timeout 120`

---

## 📊 Monitoring & Logs

### Render Logs
1. Buka Render dashboard
2. Click service Anda
3. Tab **Logs** → Lihat real-time logs
4. Tab **Metrics** → Lihat CPU/Memory usage

### Railway Logs
1. Buka Railway dashboard
2. Click project Anda
3. Tab **Deployments** → Lihat deployment history
4. Click deployment → Lihat logs

---

## 🎨 Custom Domain (Optional)

### Render
1. Tab **Settings** → **Custom Domain**
2. Add domain Anda (e.g., `tomato.yourdomain.com`)
3. Update DNS records sesuai instruksi
4. Render akan auto-provision SSL certificate

### Railway
1. Tab **Settings** → **Networking**
2. Add custom domain
3. Update DNS dengan CNAME record
4. SSL auto-provisioned

---

## 💰 Pricing & Limits

### Render Free Tier
- ✅ 512MB RAM
- ✅ Shared CPU
- ✅ Unlimited bandwidth
- ✅ Free SSL
- ⚠️ Sleep after 15 min inactivity
- ⚠️ 750 hours/month (cukup untuk 1 app 24/7)

**Upgrade ke Starter ($7/mo)**:
- No sleep
- Faster builds
- Priority support

### Railway Free Tier
- ✅ 512MB RAM, 1GB disk
- ✅ $5 free credit/month (~500 hours)
- ✅ No sleep
- ✅ Free SSL

**Pay-as-you-go after credit**:
- $0.000463/GB-hour (RAM)
- ~$10/month untuk always-on app

---

## 🔐 Environment Variables (if needed)

Jika perlu tambah environment variables:

### Render
1. Tab **Environment** 
2. Add key-value pairs
3. Click **Save Changes**
4. App auto-redeploy

### Railway
1. Tab **Variables**
2. Click **+ New Variable**
3. Add key-value
4. Saved automatically

**Common Variables**:
```
FLASK_ENV=production
MAX_CONTENT_LENGTH=16777216
```

---

## ✅ Post-Deployment Checklist

- [ ] App URL bisa diakses
- [ ] Upload gambar bekerja
- [ ] Prediction akurat
- [ ] Camera mode bekerja (HTTPS required)
- [ ] Response time acceptable (<5 detik)
- [ ] No errors di logs
- [ ] Test dari HP/tablet
- [ ] Share URL ke teman untuk test

---

## 📱 Testing Camera Feature

⚠️ **Important**: Camera akses **hanya bekerja di HTTPS**!

- ✅ Render: Auto HTTPS (aman)
- ✅ Railway: Auto HTTPS (aman)
- ❌ HTTP: Camera akan block oleh browser

---

## 🆘 Need Help?

**Render Docs**: https://render.com/docs
**Railway Docs**: https://docs.railway.app

**Common Commands**:
```bash
# Check logs
# (Dari dashboard masing-masing platform)

# Redeploy manual
# Render: Click "Manual Deploy" button
# Railway: Push ke GitHub (auto-deploy)

# Rollback
# Render: Tab "Events" → Click previous deploy
# Railway: Tab "Deployments" → Click previous deployment
```

---

## 🎉 Success!

Jika semua berjalan lancar, aplikasi Anda sekarang:
- ✅ Live di internet
- ✅ Bisa diakses siapa saja
- ✅ Free (dengan limitations)
- ✅ Auto-deploy on git push
- ✅ SSL/HTTPS enabled

**Share your app**: Kirim URL ke teman/klien! 🚀
