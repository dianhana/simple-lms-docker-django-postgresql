# 📚 Simple LMS - Django, Docker, PostgreSQL

## 📝 Deskripsi

Project ini merupakan sebuah aplikasi **Learning Management System (LMS) sederhana** yang dikembangkan menggunakan framework Django. Aplikasi ini bertujuan untuk mensimulasikan sistem pembelajaran berbasis web dengan memanfaatkan teknologi containerization menggunakan Docker.

Dalam project ini, Django digunakan sebagai backend untuk mengelola logika aplikasi, sedangkan PostgreSQL digunakan sebagai sistem manajemen basis data. Seluruh aplikasi dijalankan di dalam container Docker sehingga memudahkan proses deployment, menjaga konsistensi environment, dan menghindari konflik dependensi pada sistem lokal.

---

## ⚙️ Teknologi yang Digunakan

Project ini dibangun menggunakan beberapa teknologi utama, yaitu Python sebagai bahasa pemrograman, Django sebagai web framework, PostgreSQL sebagai database, serta Docker dan Docker Compose untuk menjalankan aplikasi dalam container.

---

## 🚀 Cara Menjalankan Project

Untuk menjalankan project ini, pertama-tama clone repository dari GitHub ke komputer lokal. Setelah itu, masuk ke dalam folder project dan jalankan perintah Docker Compose untuk membangun serta menjalankan container.

```bash
git clone https://github.com/dianhana/simple-lms-docker-django-postgresql.git
cd simple-lms
docker-compose up --build
```

Setelah proses build selesai, aplikasi dapat diakses melalui browser pada alamat:
http://localhost:8000

---

## 🗄️ Konfigurasi Database

Database yang digunakan dalam project ini adalah PostgreSQL yang sudah terintegrasi di dalam Docker Compose. Konfigurasi database diatur menggunakan environment variable yang dapat dilihat pada file `.env.example`.

---

## 📌 Fitur

Aplikasi ini memiliki beberapa fitur utama, antara lain integrasi Django dengan PostgreSQL, penggunaan Docker untuk containerization, serta dukungan auto-reload saat proses development berlangsung.

---

## ❗ Catatan

Sebelum menjalankan project, pastikan Docker Desktop sudah aktif. Selain itu, pastikan port 8000 tidak digunakan oleh aplikasi lain agar tidak terjadi konflik. File `.env` tidak disertakan dalam repository untuk menjaga keamanan data sensitif.

---

## 👨‍💻 Author

Dian Hana Kartiko Sari
Mahasiswa Informatika - UDINUS

---

## ✅ Status Project

Project ini telah berhasil dijalankan menggunakan Docker dan sesuai dengan kebutuhan tugas yang diberikan.
