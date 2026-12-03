# 🏋️ Fitnes Klub Tizimi (`fitness_app`)

> **Kurs:** Introduction to Django — Variant №12  
> **App:** `fitness` | **Modellar:** `Specialty`, `Trainer`, `Member`, `Session`

---

## 📋 Loyiha rejasi

### 1. Modellar va ularning bog'lanishlari
| Model | Asosiy maydonlar | Bog'lanishlar |
|---|---|---|
| `Specialty` | `name` | 1 ta mutaxassislikda ko'p trener (`One-to-Many`) |
| `Trainer` | `name`, `specialty`, `experience`, `image` | `specialty` → `ForeignKey(Specialty)` |
| `Member` | `name`, `phone`, `email`, `membership_type`, `trainer`, `joined_at` | `trainer` → `ForeignKey(Trainer)` |
| `Session` | `title`, `trainer`, `members`, `date`, `time`, `duration_minutes`, `description` | `trainer` → `ForeignKey(Trainer)`, `members` → `ManyToManyField(Member)` |

### 2. Sahifalar (CRUD + Auth + API)
- **Bosh sahifa (`/`)**: Umumiy statistika va yaqin mashg'ulotlar jadvali
- **Trenerlar (`/trainers/`, `/trainers/create/`, `/trainers/<pk>/`, `/trainers/<pk>/edit/`, `/trainers/<pk>/delete/`)**
- **A'zolar (`/members/`, `/members/create/`, `/members/<pk>/`, `/members/<pk>/edit/`, `/members/<pk>/delete/`)**
- **Mashg'ulotlar (`/sessions/`, `/sessions/create/`, `/sessions/<pk>/`, `/sessions/<pk>/edit/`, `/sessions/<pk>/delete/`)**
- **Autentifikatsiya (`/login/`, `/logout/`, `/register/`)**
- **REST API (`/api/fitness/`, `/api/members/`, `/api/sessions/`)**

### 3. Foydalanuvchi rollari
- **Mehmon (Guest):** Bosh sahifa, login/register sahifalari va trener profilini ko'ra oladi.
- **Ro'yxatdan o'tgan foydalanuvchi (`@login_required`):** Trener, a'zo va mashg'ulotlar ro'yxatini ko'rish, qo'shish, tahrirlash va o'chirish imkoniyatiga ega.
- **Administrator (Superuser):** `/admin/` paneli orqali barcha modellar va foydalanuvchilarni boshqaradi.

---

## 🚀 Ishga tushirish

```bash
# 1. Virtual muhit yaratish va faollashtirish
python -m venv env
env\Scripts\activate          # Windows
# source env/bin/activate     # macOS / Linux

# 2. Kutubxonalarni o'rnatish
pip install -r requirements.txt

# 3. Migratsiya va server
cd fitness_app
python manage.py migrate
python manage.py runserver

# 4. Testlarni ishga tushirish
pytest -v
```
