## Analisis Code Smell pada ValidatorManager (Sebelum Refactor)

### 1. Pelanggaran SRP (Single Responsibility Principle)
Class `ValidatorManager`:
- Memvalidasi SKS
- Memvalidasi prasyarat
- Menampilkan output ke terminal

Artinya satu class memiliki lebih dari satu alasan untuk berubah, sehingga melanggar SRP.

### 2. Pelanggaran OCP (Open/Closed Principle)
Aturan validasi ditulis secara hardcoded di dalam method `validate()` menggunakan if/else.
Jika ingin menambah rule baru (misalnya batas minimal SKS, validasi status keuangan, dll),
maka kita **harus mengubah** isi method `validate()`. Hal ini melanggar OCP karena class
tidak tertutup terhadap modifikasi.

### 3. Pelanggaran DIP (Dependency Inversion Principle)
`ValidatorManager` bergantung langsung pada detail implementasi (logika if/else) di dalamnya.
Tidak ada abstraksi (interface/kontrak) untuk rule validasi. Modul high-level dan low-level
bercampur di satu tempat, sehingga melanggar DIP.
