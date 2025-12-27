# 📈 Regresi Linear – Metode Numerik

Penerapan metode regresi linear sebagai bagian dari tugas mata kuliah **Metode Numerik**.  
Program ini digunakan untuk memprediksi jumlah penjualan berdasarkan biaya iklan menggunakan pendekatan **least squares**.

---

## 👤 Identitas Mahasiswa
- **Nama**: Jasmine Saputra  
- **NIM**: 21120123145  
- **Mata Kuliah**: Metode Numerik  
- **Universitas**: Universitas Diponegoro  

---

## 🧠 Deskripsi Singkat
Regresi linear merupakan salah satu metode numerik yang digunakan untuk memodelkan hubungan linear antara dua variabel, yaitu variabel bebas dan variabel terikat.  
Pada penerapan ini, regresi linear digunakan untuk menganalisis hubungan antara **biaya iklan** sebagai variabel bebas dan **jumlah penjualan** sebagai variabel terikat.

Model regresi linear dinyatakan dengan persamaan:

\[
y = a + bx
\]

di mana:
- \( a \) adalah intercept  
- \( b \) adalah slope  

Nilai \( a \) dan \( b \) dihitung menggunakan metode **least squares**.

---

## 📊 Data Contoh
| Biaya Iklan | Penjualan |
|------------|-----------|
| 1 | 2 |
| 2 | 4 |
| 3 | 5 |
| 4 | 4 |
| 5 | 6 |

---

## 💻 Implementasi Program
Program diimplementasikan menggunakan **Python**, dengan bantuan library:
- `NumPy` untuk perhitungan numerik
- `Matplotlib` untuk visualisasi grafik

### Contoh Output
- Nilai intercept dan slope
- Grafik data asli dan garis regresi linear

---

## ▶️ Cara Menjalankan Program
1. Pastikan Python sudah terinstall
2. Install library yang dibutuhkan:
   ```bash
   pip install numpy matplotlib
