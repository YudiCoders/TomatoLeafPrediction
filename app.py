from flask import Flask, request, jsonify, render_template
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os
from werkzeug.utils import secure_filename
from PIL import Image  # Wajib install: pip install Pillow

app = Flask(__name__)

# ==========================================
# 1. KONFIGURASI
# ==========================================
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
MODEL_PATH = 'mobilenetv2_tomato_fix.keras'  # Pastikan nama file model sesuai dengan yang Anda punya

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # Maksimal ukuran file 16MB

# Buat folder uploads jika belum ada
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ==========================================
# 2. LOAD MODEL & KELAS
# ==========================================
print("Loading model...")
try:
    model = load_model(MODEL_PATH)
    print("✅ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    print("Pastikan file .keras ada di folder yang sama!")

# Daftar Kelas (Pastikan urutan sesuai dengan training generator Anda)
CLASS_NAMES = [
    'Tomato_Bacterial_Spot',
    'Tomato_Early_Blight',
    'Tomato_Healty',
    'Tomato_Late_Blight',
    'Tomato_Leaf_Mold',
    'Tomato_Mosaic_Virus',
    'Tomato_Septoria_Leaf_Spot',
    'Tomato_Spider_mites-Two-Spotted',
    'Tomato_Target_Spot',
    'Tomato_Wilt_Fusarium',
    'Tomato_Yellow_Leaf_Curl'
]

# ==========================================
# 3. FUNGSI HELPER (CROP & TTA)
# ==========================================
def allowed_file(filename):
    """Cek ekstensi file yang diizinkan"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def crop_center_square(img):
    """
    Memotong bagian tengah gambar menjadi persegi (Square Crop).
    Agar gambar tidak gepeng (distorsi) saat di-resize.
    """
    width, height = img.size
    new_edge = min(width, height)
    
    left = (width - new_edge) / 2
    top = (height - new_edge) / 2
    right = (width + new_edge) / 2
    bottom = (height + new_edge) / 2
    
    return img.crop((left, top, right, bottom))

def prepare_tta_batch(img_path):
    """
    Versi UPDATE:
    1. Menggunakan 'with' agar file otomatis tertutup (Anti-PermissionError).
    2. Convert 'RGB' agar aman untuk file PNG (Anti-ValueError).
    """
    batch_images = []
    
    # Gunakan 'with' supaya file langsung ditutup setelah dibaca
    with Image.open(img_path) as img:
        # PENTING: Ubah ke RGB (cegah error jika user upload PNG transparan)
        img = img.convert('RGB')
        
        # 1. Crop & Resize
        img = crop_center_square(img)
        
        # Cek versi Pillow untuk metode resize yang aman
        if hasattr(Image, 'LANCZOS'):
            resize_method = Image.LANCZOS
        else:
            resize_method = Image.ANTIALIAS
            
        img = img.resize((224, 224), resize_method)
        
        # --- Variasi 1: Normal ---
        batch_images.append(image.img_to_array(img))
        
        # --- Variasi 2: Flip Horizontal ---
        img_flip_h = img.transpose(Image.FLIP_LEFT_RIGHT)
        batch_images.append(image.img_to_array(img_flip_h))
        
        # --- Variasi 3: Flip Vertikal ---
        img_flip_v = img.transpose(Image.FLIP_TOP_BOTTOM)
        batch_images.append(image.img_to_array(img_flip_v))
    
    # Di luar blok 'with', file img_path sudah bebas/close. Aman dihapus os.remove.
    
    # Jadikan Array & Rescale
    batch_array = np.array(batch_images)
    batch_array = batch_array / 255.0
    
    return batch_array

# ==========================================
# 4. ROUTES (HALAMAN WEB)
# ==========================================
@app.route('/')
def home():
    """Tampilkan halaman utama"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Proses upload dan prediksi"""
    # 1. Validasi File
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Please upload PNG, JPG, or JPEG'}), 400
    
    filepath = None
    try:
        # 2. Simpan File Sementara
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # 3. Proses Gambar dengan TTA (Dapat 3 Variasi)
        tta_batch = prepare_tta_batch(filepath)
        
        # 4. Prediksi Batch (Model menebak 3 gambar sekaligus)
        predictions = model.predict(tta_batch)
        
        # Debug: Print predictions untuk troubleshooting
        print(f"Raw predictions shape: {predictions.shape}")
        print(f"Raw predictions:\n{predictions}")
        
        # Validasi: Cek jika ada NaN atau Inf
        if np.any(np.isnan(predictions)) or np.any(np.isinf(predictions)):
            raise ValueError("Model menghasilkan nilai NaN atau Infinity. Cek preprocessing gambar!")
        
        # 5. Hitung Rata-rata Prediksi (Voting)
        # axis=0 artinya rata-rata vertikal (antar variasi gambar)
        avg_prediction = np.mean(predictions, axis=0)
        
        print(f"Average prediction: {avg_prediction}")
        print(f"Sum of avg_prediction: {np.sum(avg_prediction)}")
        
        # Validasi: Cek jika avg_prediction mengandung NaN
        if np.any(np.isnan(avg_prediction)):
            raise ValueError("Rata-rata prediksi menghasilkan NaN!")
        
        # 6. Ambil Hasil Tertinggi
        predicted_class_idx = np.argmax(avg_prediction)
        predicted_class = CLASS_NAMES[predicted_class_idx]
        confidence = float(avg_prediction[predicted_class_idx])
        
        print(f"Predicted class: {predicted_class}, Confidence: {confidence}")
        
        # 7. Logika jika Confidence Rendah (< 50%)
        if confidence < 0.50:
            result_json = {
                'success': True,
                'prediction': "Tidak Dikenali / Ragu-ragu",
                'confidence': f"{confidence*100:.2f}% (Terlalu Rendah)",
                'message': "Mohon foto ulang lebih dekat ke daun dan pastikan fokus."
            }
        else:
            # Ambil Top 3 kemungkinan
            top_3_idx = np.argsort(avg_prediction)[-3:][::-1]
            top_3_predictions = [
                {
                    'class': CLASS_NAMES[idx],
                    'confidence': float(avg_prediction[idx])
                }
                for idx in top_3_idx
            ]
            
            result_json = {
                'success': True,
                'prediction': predicted_class,
                'confidence': f"{confidence*100:.2f}%",
                'top_3': top_3_predictions
            }
        
        # 8. Hapus file upload agar hemat storage
        if os.path.exists(filepath):
            os.remove(filepath)
            
        return jsonify(result_json)
    
    except Exception as e:
        # Hapus file jika terjadi error
        if filepath and os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Cek status server"""
    return jsonify({'status': 'healthy', 'model_loaded': model is not None})

if __name__ == '__main__':
    # Port dari environment variable (untuk Render/Railway)
    # Fallback ke 5000 untuk development lokal
    port = int(os.environ.get('PORT', 5000))
    
    # Debug=False untuk production, True untuk development
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    app.run(debug=debug_mode, host='0.0.0.0', port=port)