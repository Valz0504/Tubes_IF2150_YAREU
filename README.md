# YAREU - Your Action to Reuse & Unite

## Menjalankan Aplikasi (Development)

1. **Buat virtual environment**

   - Windows
     ```powershell
     python -m venv .venv
     ```
   - macOS
     ```bash
     python3 -m venv .venv
     ```

2. **Aktifkan virtual environment**

   - Windows
     ```powershell
     .venv\Scripts\activate
     ```
   - macOS
     ```bash
     source .venv/bin/activate
     ```

3. **Jalankan aplikasi Flet (MVC)**

```bash
uv run flet run src/views
```

## Struktur Codebase

- `controllers/`: kelas Manager.
- `models/`: kelas dan schema Entity
- `database/`: model dan query ke basis data.
- `views/`: kelas Form & Display.

## Command Lainnya

Untuk memperbarui [requirements.txt](requirements.txt) setelah meng-install dependencies baru:

```bash
pip freeze > requirements.txt
```

Untuk melakukan formatting agar codebase memiliki penulisan yang seragam:

```bash
black .
```
