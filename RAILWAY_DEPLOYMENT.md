# 🚂 Railway Deployment Guide (No Credit Card Needed!)

## Kenapa Railway Lebih Mudah:
- ✅ **GRATIS tanpa credit card**
- ✅ $5 free credit per bulan (~500 jam runtime)
- ✅ Lebih cepat deployment (~2 menit)
- ✅ Auto-deploy on git push
- ✅ No sleep/wake delay (lebih baik dari Render free)

---

## 📝 Step-by-Step Deployment ke Railway

### Step 1: Login ke Railway

1. Buka: **https://railway.app**
2. Click **"Login"** → **"Login with GitHub"**
3. Authorize Railway untuk akses GitHub Anda

### Step 2: Create New Project

1. Di Railway dashboard, click **"New Project"**
2. Pilih **"Deploy from GitHub repo"**
3. Cari dan pilih: **`cudid/Tomato-Disease-Predictor`**
4. Click repository untuk deploy

### Step 3: Wait for Deployment

Railway akan otomatis:
- ✅ Detect Python runtime
- ✅ Baca `Procfile` 
- ✅ Install dependencies dari `requirements.txt`
- ✅ Start aplikasi dengan gunicorn

**Status deployment**: Lihat di tab "Deployments"
- Building → Installing dependencies
- Deploying → Starting server
- Active → **LIVE!** 🎉

### Step 4: Generate Public URL

Setelah deployment selesai (status "Active"):

1. Click tab **"Settings"**
2. Scroll ke section **"Networking"**
3. Click button **"Generate Domain"**
4. Railway akan kasih URL: `https://tomato-disease-predictor-production-XXXX.up.railway.app`
5. **Copy URL tersebut** - ini adalah URL public aplikasi Anda!

### Step 5: Test Aplikasi

1. Buka URL yang di-generate Railway
2. Test upload gambar daun tomat
3. Verify prediction works!

---

## 🔍 Monitoring

### Check Deployment Logs:
1. Click tab **"Deployments"**
2. Click deployment yang active
3. Lihat real-time logs:
   - Loading model...
   - ✅ Model loaded successfully!
   - Gunicorn starting...

### Check Metrics:
1. Tab **"Metrics"**
2. Lihat:
   - CPU usage
   - Memory usage (~500MB expected)
   - Network traffic

---

## ⚠️ Troubleshooting

### Error: "Build Failed"

**Check logs** untuk error spesifik. Common issues:

**1. TensorFlow Installation Error**
```
ERROR: Could not find a version that satisfies tensorflow>=2.13.0
```

**Solution**: Railway mungkin perlu versi spesifik. Update `requirements.txt`:
```diff
-tensorflow>=2.13.0
+tensorflow-cpu==2.15.0
```

Commit dan push:
```bash
git add requirements.txt
git commit -m "Use specific tensorflow version"
git push
```
Railway akan auto-redeploy!

**2. Out of Memory**
```
Error: Process killed (OOM)
```

**Solution**: Model + TensorFlow memang berat. Coba:
- Gunakan `tensorflow-cpu` (lebih ringan)
- Atau upgrade ke Railway Pro (lebih banyak RAM)

**3. Application Error - Timeout**

**Check** apakah app.py sudah baca PORT:
- ✅ Sudah fixed! Code Anda sudah benar

---

## 💰 Railway Pricing

### Free Tier (Trial):
- ✅ $5 credit per bulan
- ✅ ~500 jam runtime (20+ hari 24/7)
- ✅ 512MB RAM, 1GB Disk
- ✅ No credit card required

**Setelah trial credit habis**:
- Perlu payment method untuk continue
- Pay-as-you-go: ~$5-10/bulan untuk ML app
- Atau switch ke platform lain

---

## 🎯 Tips

### Auto-Deploy on Push:
Setelah setup, setiap kali Anda:
```bash
git add .
git commit -m "Update feature"
git push
```
Railway otomatis deploy versi terbaru! 🚀

### Environment Variables (jika perlu):
1. Tab **"Variables"**
2. Add variables (contoh):
   ```
   FLASK_ENV=production
   MAX_CONTENT_LENGTH=16777216
   ```

### Rollback ke Version Sebelumnya:
1. Tab **"Deployments"**
2. Pilih deployment sebelumnya
3. Click **"Redeploy"**

---

## ✅ Verification Checklist

Setelah deployment:

- [ ] Status deployment = "Active" (hijau)
- [ ] Domain sudah di-generate
- [ ] URL bisa dibuka di browser
- [ ] Homepage tampil dengan benar
- [ ] Upload image works
- [ ] Prediction works dengan hasil akurat
- [ ] Camera mode works (HTTPS otomatis aktif)
- [ ] Logs tidak ada error critical

---

## 🆘 Perbandingan Platform

| Feature | Railway Free | Render Free |
|---------|-------------|-------------|
| Credit Card | ❌ **Tidak perlu** | ✅ **WAJIB** |
| Sleep/Wake | ❌ No | ✅ Yes (15 min) |
| Monthly Limit | $5 credit (~500 hrs) | 750 hours |
| RAM | 512MB | 512MB |
| Deployment Speed | ⚡ Fast (2-3 min) | 🐢 Slower (5-8 min) |
| ML Model Support | ✅ Good | ✅ Good |

**Verdict**: Railway lebih mudah untuk getting started! 🏆

---

## 🎉 Done!

Jika semua berjalan lancar, aplikasi Anda:
- ✅ Live di internet
- ✅ Bisa diakses siapa saja
- ✅ HTTPS enabled (SSL otomatis)
- ✅ Auto-deploy on git push

**Share URL Anda:** Kirim ke teman untuk coba! 🚀
