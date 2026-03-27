# Simple LMS - Django, Docker, PostgreSQL

## Deskripsi

Project ini merupakan aplikasi Learning Management System (LMS) sederhana yang dikembangkan menggunakan framework Django. Aplikasi ini bertujuan untuk mensimulasikan sistem pembelajaran berbasis web sekaligus memahami proses deployment aplikasi menggunakan Docker.

Dalam project ini, Django digunakan sebagai backend untuk mengelola logika aplikasi, sedangkan PostgreSQL digunakan sebagai sistem manajemen basis data. Seluruh aplikasi dijalankan dalam container Docker sehingga memudahkan proses setup, menjaga konsistensi environment, dan menghindari konflik dependensi pada sistem lokal.

Project ini masih berada pada tahap dasar (basic setup), namun telah mencakup konfigurasi penting seperti integrasi database, penggunaan environment variable, serta containerization menggunakan Docker.

---

## Teknologi yang Digunakan

Teknologi utama yang digunakan dalam project ini antara lain:

* Python 3.11
* Django 6.x
* PostgreSQL 13
* Docker dan Docker Compose

---

## Struktur Project

Struktur utama project ini adalah sebagai berikut:

* config/ : Berisi konfigurasi utama Django (settings, urls, wsgi, asgi)
* manage.py : File utama untuk menjalankan perintah Django
* Dockerfile : Konfigurasi untuk membangun image Docker
* docker-compose.yml : Konfigurasi service (web dan database)
* .env : File environment variable (tidak disertakan di repository)
* .env.example : Contoh konfigurasi environment
* images/ : Berisi screenshot hasil running aplikasi

---

## Konfigurasi Environment

Sebelum menjalankan project, perlu dibuat file `.env` berdasarkan `.env.example`.

Contoh isi file `.env`:

POSTGRES_DB=lms_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=db
POSTGRES_PORT=5432

---

## Cara Menjalankan Project

Langkah-langkah untuk menjalankan aplikasi:

1. Clone repository:
   git clone https://github.com/dianhana/simple-lms-docker-django-postgresql.git

2. Masuk ke folder project:
   cd simple-lms

3. Buat file `.env` berdasarkan `.env.example`

4. Jalankan Docker Compose:
   docker-compose up --build

5. Jalankan migrasi database:
   docker exec -it django_app python manage.py migrate

6. Buat superuser:
   docker exec -it django_app python manage.py createsuperuser

7. Akses aplikasi melalui browser:
   http://localhost:8001

8. Akses halaman admin:
   http://localhost:8001/admin

---

## Environment Variables Explanation

Project ini menggunakan environment variables untuk menyimpan konfigurasi database agar lebih aman dan fleksibel. Variabel ini disimpan dalam file `.env`.

Penjelasan masing-masing variabel:

* POSTGRES_DB: Nama database yang digunakan oleh PostgreSQL
* POSTGRES_USER: Username untuk mengakses database
* POSTGRES_PASSWORD: Password untuk database
* POSTGRES_HOST: Host database (menggunakan nama service yaitu `db`)
* POSTGRES_PORT: Port yang digunakan PostgreSQL (default: 5432)

Dengan menggunakan environment variables, konfigurasi dapat dengan mudah diubah tanpa perlu mengedit kode program secara langsung.

---

## Konfigurasi Database

Database PostgreSQL dijalankan dalam container terpisah dan terhubung dengan aplikasi Django melalui Docker network. Konfigurasi database diambil dari environment variable yang didefinisikan pada file `.env`.

Dengan konfigurasi ini, Django dapat langsung terhubung ke database menggunakan hostname `db` tanpa perlu instalasi PostgreSQL secara manual di sistem lokal.

---

## Fitur

Fitur yang tersedia dalam project ini antara lain:

* Integrasi Django dengan PostgreSQL
* Containerization menggunakan Docker
* Penggunaan Docker Compose untuk multi-container
* Konfigurasi environment variable menggunakan file `.env`
* Auto-reload saat development
---

## Penjelasan Tambahan

Selama proses pengembangan, project ini memberikan pemahaman mengenai bagaimana menghubungkan aplikasi Django dengan database PostgreSQL dalam lingkungan Docker. Selain itu, penggunaan Docker Compose mempermudah dalam mengelola beberapa service sekaligus, seperti web dan database, sehingga aplikasi dapat berjalan secara terintegrasi.

Beberapa kendala yang sempat dihadapi antara lain konfigurasi environment variable yang tidak terbaca, koneksi database yang gagal, serta penyesuaian antar container. Namun, kendala tersebut dapat diatasi dengan memastikan konfigurasi yang tepat pada file `.env`, `settings.py`, dan `docker-compose.yml`.

Melalui project ini, dapat disimpulkan bahwa penggunaan Docker sangat membantu dalam proses pengembangan aplikasi modern karena membuat environment menjadi lebih konsisten, mudah direplikasi, dan lebih terstruktur.



