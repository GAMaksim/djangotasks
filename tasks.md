# 🏋️ Introduction to Django — Uy vazifalari (tasks.md)

> **Kurs:** Introduction to Django  
> **O'qituvchi:** Erkaboy Qadamboyev  
> **Muddat:** har bir vazifa — keyingi darsgacha

## 👤 Mening variantim

| Jurnal raqami | Mavzu | Project (`startproject`) | App (`startapp`) | Asosiy model | Maydonlar |
|:---:|---|---|---|---|---|
| **12** | Fitnes klub | `fitness_app` | `fitness` | `Trainer` | `name`, `specialty`, `experience` (+ `image` 11-haftada) |

**14-hafta (kengaytirilgan loyiha):** Fitnes klub tizimi → modellar: `Trainer`, `Member`, `Session`  
**12-hafta (API endpoint):** `fitness` → `/api/fitness/`

---

## ⚠️ Muhim eslatma — Har doim Virtual Muhit (venv) ishlating!

> [!CAUTION]
> **Barcha buyruqlarni faqat virtual muhit faollashtirilgan holda bajaring!**
> Terminalda `(env)` belgisi ko'rinishi shart.

```bash
# 1. Virtual muhit yaratish (faqat birinchi marta)
python -m venv env

# 2. Faollashtirish
env\Scripts\activate          # Windows
source env/bin/activate       # macOS / Linux

# 3. Muhitdan chiqish (loyiha bilan ish tugagach)
deactivate
```

> [!TIP]
> **`(env)` belgisi terminalda ko'rinsa** — muhit faol, `pip install` va `python manage.py` buyruqlarini bemalol ishlatavering.
> Ko'rinmasa — avval `env\Scripts\activate` ni bajaring!

---

## 📊 Progress

| Hafta | Mavzu | Holat |
|:---:|---|:---:|
| 1 | Django bilan tanishuv | ✅ |
| 2 | Loyiha strukturasi | ✅ |
| 3 | Modellar | ✅ |
| 4 | Views va Templates | ✅ |
| 5 | URLs va Routing | ✅ |
| 6 | Formalar | ✅ |
| 7 | Model bog'lanishlari va optimizatsiya | ✅ |
| 8 | Authentication | ✅ |
| 9 | Middleware | ✅ |
| 10 | Static Files | ✅ |
| 11 | File Uploads | ✅ |
| 12 | Django REST Framework | ✅ |
| 13 | Testlash (pytest) | ✅ |
| 14 | Kichik loyiha | ✅ |
| 15 | Yakuniy loyiha | ✅ |

---

## 📚 Mundarija

1. [1-hafta](#1-hafta--django-bilan-tanishuv)
2. [2-hafta](#2-hafta--django-loyiha-strukturasi)
3. [3-hafta](#3-hafta--django-modellari)
4. [4-hafta](#4-hafta--django-views-va-templates)
5. [5-hafta](#5-hafta--django-urls-va-routing)
6. [6-hafta](#6-hafta--django-formalar)
7. [7-hafta](#7-hafta--model-bog'lanishlari-va-optimizatsiya)
8. [8-hafta](#8-hafta--django-authentication)
9. [9-hafta](#9-hafta--django-middleware)
10. [10-hafta](#10-hafta--django-static-files)
11. [11-hafta](#11-hafta--django-file-uploads)
12. [12-hafta](#12-hafta--django-rest-framework-drf)
13. [13-hafta](#13-hafta--djangoda-testlash)
14. [14-hafta](#14-hafta--kichik-loyiha-yaratish)
15. [15-hafta](#15-hafta--yakuniy-loyiha)

---

## 1-HAFTA — Django bilan tanishuv

### 📖 Nazariy qism
- [ ] **1-topshiriq — Veb-freymvork nima?** Veb-freymvork nima ekanini o'z so'zingiz bilan tushuntiring.
- [ ] **2-topshiriq — Django xususiyatlari.** Django'ning 2–3 ta asosiy xususiyatini sanab bering.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Python va Django o'rnatish.** Python va Django'ni kompyuteringizga o'rnating.
- [ ] **4-topshiriq — Shaxsiy loyiha yaratish.**
  - Jadvaldan o'z loyiha nomingizni tanlab, shu nomda yangi Django loyihasi yarating.
  - `runserver` bilan ishga tushirib, natijani brauzerda ko'ring.
- [ ] **5-topshiriq — Kichik o'zgartirish.** `settings.py` faylida `LANGUAGE_CODE` qatorini `'uz'` ga o'zgartiring.

```bash
pip install django
django-admin startproject fitness_app
cd fitness_app
python manage.py runserver
```

---

## 2-HAFTA — Django loyiha strukturasi

### 📖 Nazariy qism
- [ ] **1-topshiriq — Loyiha fayllari.** Django loyihasidagi asosiy fayllarni sanab bering (`manage.py`, `settings.py`, `urls.py` va h.k.).
- [ ] **2-topshiriq — Project va App farqi.** Project va app o'rtasidagi farqni o'z so'zingiz bilan tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Loyiha fayllarini o'rganish.**
  - `settings.py` ichida `INSTALLED_APPS`, `DATABASES`, `TIME_ZONE` qatorlarini toping.
  - `urls.py` ichida `urlpatterns` ro'yxati qayerdaligini toping.
  - 🎓 **Darsda:** qatorlarni ekranda ko'rsating va har birining vazifasini og'zaki tushuntiring.
- [ ] **4-topshiriq — Yangi ilova yaratish.** `startapp` bilan jadvaldagi nomda ilova yarating.
- [ ] **5-topshiriq — Ilovani loyihaga ulash.** Ilovani `settings.py` dagi `INSTALLED_APPS` ro'yxatiga qo'shing.

```bash
python manage.py startapp fitness
```

```python
INSTALLED_APPS = [
    # ...
    'fitness',
]
```

---

## 3-HAFTA — Django modellari

### 📖 Nazariy qism
- [ ] **1-topshiriq — Django ORM.** ORM nima ekanini va nima uchun kerakligini tushuntiring.
- [ ] **2-topshiriq — Migratsiyalar.** `makemigrations` va `migrate` nima uchun kerakligini va farqini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Model yaratish.** `models.py` da jadvaldagi model nomi va maydonlar asosida model yozing.
- [ ] **4-topshiriq — Migratsiya qilish.** `makemigrations` va `migrate` ni bajaring.
- [ ] **5-topshiriq — Admin panelda boshqarish.**
  - Modelni `admin.py` da ro'yxatdan o'tkazing.
  - Admin panel orqali **kamida 2 ta yozuv** qo'shing.
  - 🎓 **Darsda:** qo'shgan yozuvlaringizni ko'rsating.

```python
# fitness/models.py
from django.db import models

class Trainer(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    experience = models.PositiveIntegerField()  # yillarda
```

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

---

## 4-HAFTA — Django Views va Templates

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — View va Template.** Har birining nima uchun kerakligini tushuntiring.
- [ ] **2-topshiriq — FBV va CBV.** Function-based va class-based view farqini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Function-based view.** Barcha yozuvlarni ro'yxat qilib qaytaruvchi FBV yozing.
- [ ] **4-topshiriq — Template.** Shu view uchun template yarating va `{% for %}` bilan ro'yxatni ko'rsating.
- [ ] **5-topshiriq — Class-based view.** 3-topshiriqni `ListView` bilan qayta yozing.
  - 🎓 **Darsda:** ikkala usul ham ishlayotganini ko'rsating.

---

## 5-HAFTA — Django URLs va Routing

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Path converter.** Nima ekanini va nima uchun kerakligini tushuntiring.
- [ ] **2-topshiriq — Dinamik URL.** Oddiy URL'dan farqini misol bilan tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Ro'yxat sahifasi uchun URL.** 4-haftadagi view uchun `urls.py` da oddiy pattern yarating (masalan: `'trainers/'`).
- [ ] **4-topshiriq — Dinamik URL.** Bitta obyektni ko'rsatuvchi view yozing va `<int:pk>` kabi path converter bilan URL yarating.
- [ ] **5-topshiriq — `{% url %}` tegi.** Ro'yxatdagi har bir elementga detail sahifasiga havola qo'shing.
  - 🎓 **Darsda:** havolani bosib, dinamik sahifaga o'tishni ko'rsating.

```python
urlpatterns = [
    path('trainers/', views.trainer_list, name='trainer_list'),
    path('trainers/<int:pk>/', views.trainer_detail, name='trainer_detail'),
]
```

---

## 6-HAFTA — Django Formalar

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Forms moduli.** Nima uchun kerakligini tushuntiring.
- [ ] **2-topshiriq — GET va POST.** Farqini forma misolida tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Forma yaratish.** Model maydonlariga mos forma klassini `forms.py` da yozing.
- [ ] **4-topshiriq — View'da qayta ishlash.** Formani ko'rsatuvchi va POST orqali qabul qiluvchi view yozing (`is_valid()` ishlatilishi shart).
- [ ] **5-topshiriq — Xatolikni ko'rsatish.** Template'da formani chiqaring, noto'g'ri ma'lumot kiritilganda xatolik ko'rinishini tekshiring.
  - 🎓 **Darsda:** to'g'ri va noto'g'ri ma'lumot bilan sinab ko'rsating.

---

## 7-HAFTA — Model bog'lanishlari va optimizatsiya

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Model bog'lanishlari.** One-to-One, One-to-Many, Many-to-Many farqini misollar bilan tushuntiring.
- [ ] **2-topshiriq — Query optimizatsiya.** `select_related` nima uchun kerakligini va qaysi muammoni hal qilishini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Bog'liq model qo'shish.** Yana bitta oddiy model (masalan, `Specialty` yoki `Category`) qo'shing, `ForeignKey` bilan bog'lang va migratsiya qiling.
- [ ] **4-topshiriq — `__str__` metodi.** Asosiy modelga `__str__` qo'shing va admin panelda tekshiring.
- [ ] **5-topshiriq — `select_related()`.** Ro'yxat view'ida `select_related()` ishlatib, bog'liq modelning nomini birga chiqaring.

---

## 8-HAFTA — Django Authentication

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Autentifikatsiya.** Nima ekanini va session qanday ishlashini tushuntiring.
- [ ] **2-topshiriq — `login_required`.** Dekorator nima uchun kerakligini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Ro'yxatdan o'tish.** `UserCreationForm` yordamida sahifa yarating.
- [ ] **4-topshiriq — Login va Logout.** `LoginView` / `LogoutView` orqali (tavsiya etiladi) yoki `authenticate()` + `login()` bilan.
- [ ] **5-topshiriq — Sahifani himoyalash.** 4-haftadagi ro'yxat sahifasiga `@login_required` qo'shing.

---

## 9-HAFTA — Django Middleware

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Middleware nima.** So'rov/javob jarayonida qanday ishlashini tushuntiring.
- [ ] **2-topshiriq — Built-in middleware.** `AuthenticationMiddleware` yoki `CsrfViewMiddleware` dan birini tanlab, vazifasini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — `MIDDLEWARE` ro'yxatini o'rganish.** Har bir qatorning vazifasini aniqlang.
- [ ] **4-topshiriq — Custom middleware.** `request.path` va bajarilish vaqtini konsolga chiqaruvchi middleware yozing.
- [ ] **5-topshiriq — Middleware'ni ulash.** `MIDDLEWARE` ro'yxatiga qo'shing, bir necha sahifani oching va terminalda natijani tekshiring.

```python
import time

class TimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.time()
        response = self.get_response(request)
        print(f"{request.path} — {time.time() - start:.3f}s")
        return response
```

---

## 10-HAFTA — Django Static Files

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Static fayllar.** Nima ekanini va nima uchun kerakligini tushuntiring.
- [ ] **2-topshiriq — `STATICFILES_DIRS`.** Nima uchun kerakligini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Static papkani sozlash.** `STATIC_URL` va `STATICFILES_DIRS` ni sozlang, `static/` papkasini yarating.
- [ ] **4-topshiriq — Rasm va video.** `static/` ga **shaxsiy suratingiz**, **bitta qisqa video** va **JDU logotipini** joylang; `{% static %}` bilan `<img>` va `<video>` teglari orqali ko'rsating.
- [ ] **5-topshiriq — CSS bilan bezash.** `{% load static %}` + `{% static %}` bilan CSS faylni ulang va sahifani bezang.

```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
```

---

## 11-HAFTA — Django File Uploads

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — FileField va ImageField.** Farqini tushuntiring.
- [ ] **2-topshiriq — MEDIA sozlamalari.** `MEDIA_URL` va `MEDIA_ROOT` nima uchun kerakligini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — Rasm maydoni.** `Trainer` modeliga `image` (`ImageField`) qo'shing va migratsiya qiling.
- [ ] **4-topshiriq — Yuklash formasi va view.** `ModelForm` yarating, view'da `request.FILES` orqali qabul qiling (`enctype="multipart/form-data"` esdan chiqmasin).
- [ ] **5-topshiriq — Faylni ko'rsatish.** `MEDIA_URL`/`MEDIA_ROOT` ni sozlang va `{{ object.image.url }}` bilan rasmni chiqaring.

```python
# models.py
image = models.ImageField(upload_to='trainers/')

# settings.py
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

> 💡 `ImageField` uchun `pip install Pillow` kerak bo'ladi.

---

## 12-HAFTA — Django REST Framework (DRF)

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — API nima.** Nima ekanini va nima uchun kerakligini tushuntiring.
- [ ] **2-topshiriq — Serializer.** Qanday vazifani bajarishini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — DRF o'rnatish.** `djangorestframework` ni o'rnating va `INSTALLED_APPS` ga qo'shing.
- [ ] **4-topshiriq — Serializer va ViewSet.**
  - `ModelSerializer` → `TrainerSerializer`
  - `ModelViewSet` → `TrainerViewSet`
- [ ] **5-topshiriq — API'ni sinash.** Router bilan endpoint yarating (`router.register('fitness', TrainerViewSet)`), brauzerda `/api/fitness/` va `/api/fitness/1/` ni oching.

```bash
pip install djangorestframework
```

```python
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('fitness', TrainerViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
```

---

## 13-HAFTA — Django'da testlash

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Nima uchun test yozamiz.** Kamida 2 ta afzalligini tushuntiring.
- [ ] **2-topshiriq — pytest asoslari.** `@pytest.mark.django_db` va `assert` nima uchun kerakligini tushuntiring.

### 💻 Amaliy qism
- [ ] **3-topshiriq — pytest sozlash.** `pytest` va `pytest-django` ni o'rnating, loyiha tagida `pytest.ini` yarating va `DJANGO_SETTINGS_MODULE` ni sozlang.
- [ ] **4-topshiriq — Model testi.** `test_models.py` da `@pytest.mark.django_db` bilan: bitta obyekt yarating va `assert` bilan bir maydonini tekshiring.
- [ ] **5-topshiriq — View testi va ishga tushirish.** `test_views.py` da `client` fixture bilan `status_code == 200` ni tekshiring. `pytest` ni ishga tushirib, hammasi **passed** ekanini tekshiring.

```ini
# pytest.ini
[pytest]
DJANGO_SETTINGS_MODULE = fitness_app.settings
```

```python
import pytest
from fitness.models import Trainer

@pytest.mark.django_db
def test_trainer_create():
    trainer = Trainer.objects.create(name="Ali", specialty="Yoga", experience=5)
    assert trainer.name == "Ali"
```

---

## 14-HAFTA — Kichik loyiha yaratish

### 📖 Nazariy qism _(2–3 gapda)_
- [ ] **1-topshiriq — Git branch.** Nima uchun kerakligini tushuntiring.
- [ ] **2-topshiriq — `.gitignore`.** Nima uchun kerakligini va bo'lmasa qanday xato yuz berishi mumkinligini tushuntiring.

### 💻 Amaliy qism — **Fitnes klub tizimi** (`Trainer`, `Member`, `Session`)
- [ ] **3-topshiriq — Rejalashtirish va Git.**
  - Qisqa reja yozing: qanday modellar, sahifalar va foydalanuvchi rollari kerak.
  - `git init`, `.gitignore`, birinchi commit va GitHub'ga push.
- [ ] **4-topshiriq — Asosiy funksionallik.** Model, ro'yxat/detail view'lar, template'lar va kamida bitta forma (qo'shish yoki tahrirlash) birga ishlasin.
- [ ] **5-topshiriq — Autentifikatsiya.** Ro'yxatdan o'tish, login/logout va `@login_required` bilan kamida bitta sahifani himoyalang.

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <GITHUB_URL>
git push -u origin main
```

---

## 15-HAFTA — Yakuniy loyiha

> Uy vazifasi yo'q. 14-haftadagi loyihani yakunlab, sayqallab, sinf oldida taqdim etasiz.

### ✅ Majburiy talablar (5 ball uchun — hammasi bajarilishi kerak)
- [ ] Kamida **2 ta bog'liq model** (`ForeignKey` orqali)
- [ ] To'liq **CRUD**: ro'yxat, detail, qo'shish, tahrirlash
- [ ] Kamida bitta **forma** (`ModelForm` yoki `forms.Form`)
- [ ] **Autentifikatsiya**: ro'yxatdan o'tish, login/logout, kamida bitta himoyalangan sahifa
- [ ] Barcha modellar **admin panelda** ro'yxatdan o'tgan
- [ ] **Git + GitHub**, `.gitignore` to'g'ri sozlangan

### ⭐ Bonus (ixtiyoriy)
- [ ] **+1** — DRF orqali kamida bitta model uchun API (`ViewSet` yoki `APIView`)
- [ ] **+1** — `pytest` bilan kamida 2 ta test
- [ ] **+1** — Static fayllar bilan bezatilgan, yaxshilangan dizayn

### 🎤 Taqdimot (5–7 daqiqa)
- [ ] Loyihani jonli namoyish qilish: asosiy sahifalar, forma, login/logout
- [ ] Loyiha tuzilishini tushuntirish: model va app'lar
- [ ] Eng katta qiyinchilik va uni qanday hal qilganingiz haqida gapirish
- [ ] Savollarga javob berishga tayyor bo'lish

### 🧮 Baholash (5 ball)

| Mezon | Ta'rif | Ball |
|---|---|:---:|
| **Funksionallik** | Model, CRUD sahifalar, forma va autentifikatsiya to'liq va xatosiz ishlaydi | 3 |
| **Git va versiyalash** | GitHub'da repository bor, commit tarixi mazmunli, `.gitignore` to'g'ri | 1 |
| **Taqdimot** | Loyiha aniq taqdim etilgan, savollarga javob berilgan | 1 |

---

**Muvaffaqiyat tilaymiz! 🚀** 14 hafta davomida o'rganilgan hamma narsa shu loyihada birlashadi.
