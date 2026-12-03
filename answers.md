# 📝 Nazariy javoblar — Introduction to Django

> **Talaba:** Variant 12 — Fitnes klub  
> **Loyiha:** `fitness_app` | **App:** `fitness` | **Model:** `Trainer`

---

## 1-HAFTA — Django bilan tanishuv

### 1-topshiriq: Veb-freymvork nima?

Veb-freymvork — bu veb-ilovalarni tez va qulay yaratish uchun mo'ljallangan tayyor vositalar to'plami. U dasturchi uchun ko'p takrorlanuvchi ishlarni (HTTP so'rovlarni qayta ishlash, ma'lumotlar bazasi bilan ishlash, URL marshrutlash) o'zi bajarib beradi. Dasturchi faqat o'z loyihasining asosiy mantiqiy qismiga e'tibor qaratadi, qolgan texnik ishlarni freymvork zimmasiga oladi.

### 2-topshiriq: Django'ning 2–3 ta asosiy xususiyati

1. **"Batteries included" (Barcha narsa tayyor)** — Django'da admin panel, foydalanuvchi autentifikatsiyasi, ORM, formalar bilan ishlash kabi ko'plab imkoniyatlar ichki kutubxona sifatida tayyor keladi. Qo'shimcha paketlar o'rnatish shart emas.

2. **ORM (Object-Relational Mapping)** — Ma'lumotlar bazasi bilan ishlash uchun SQL yozish shart emas. Python klasslari orqali jadvallar yaratish va ma'lumotlarni boshqarish mumkin.

3. **Xavfsizlik** — Django avtomatik ravishda eng keng tarqalgan xakerlik hujumlaridan himoya qiladi: CSRF (saytlararo so'rov qalbakilashtirish), SQL injection (bazaga zararli so'rov yuborish), XSS (zararli skript kiritish).

---

## 2-HAFTA — Django loyiha strukturasi

### 1-topshiriq: Django loyihasidagi asosiy fayllar

| Fayl | Vazifasi |
|---|---|
| `manage.py` | Loyihani boshqarish uchun asosiy skript. Server ishga tushirish (`runserver`), migratsiya (`migrate`), superuser yaratish — hammasi shu orqali bajariladi |
| `settings.py` | Loyihaning barcha sozlamalari joylashgan fayl: ma'lumotlar bazasi, tillar, o'rnatilgan ilovalar ro'yxati, vaqt zonasi va xavfsizlik kalitlari |
| `urls.py` | URL marshrutlar — qaysi manzilga (URL) kirganda qaysi sahifa yoki view ko'rsatilishini belgilovchi fayl |
| `wsgi.py` | Loyihani prodakshnga (haqiqiy serverga) chiqarishda web-server (Gunicorn, Apache) bilan bog'lanish uchun kerak |
| `asgi.py` | Asinxron server uchun kirish nuqtasi — WebSocket va real-time ilovalar uchun ishlatiladi |
| `__init__.py` | Papkani Python paketi sifatida belgilaydi (odatda bo'sh fayl) |

### 2-topshiriq: Project va App farqi

**Project (Loyiha)** — bu butun dasturning asosi. Unda umumiy sozlamalar (`settings.py`), asosiy URL marshrutlar (`urls.py`) va barcha ilovalar ro'yxati joylashadi. Bitta loyiha bitta marta yaratiladi (masalan: `fitness_app`).

**App (Ilova)** — bu loyiha ichidagi alohida funksional modul bo'lib, aniq bir vazifani bajaradi. Masalan, `fitness` app trenerlar bilan ishlaydi. Loyihada bir nechta app bo'lishi mumkin (masalan: `fitness`, `users`, `blog`). Har bir app o'zining mustaqil modellari, view'lari, template'lari va URL'lariga ega bo'ladi.

> **Oddiy misol:** Project — bu butun boshli uy, App — uy ichidagi alohida xonalar (oshxona, yotoqxona, mehmonxona).

### Muhim qatorlar `settings.py` da

| Qator | Vazifasi |
|---|---|
| `INSTALLED_APPS` | Loyihaga ulangan barcha ilovalar ro'yxati. Yangi app yaratganda shu yerga qo'shish shart |
| `DATABASES` | Ma'lumotlar bazasi sozlamasi. Django standart holda SQLite ishlatadi |
| `TIME_ZONE` | Loyihadagi vaqt zonasi (masalan: `'UTC'` yoki `'Asia/Tashkent'`) |
| `LANGUAGE_CODE` | Loyiha tili (biz `'uz'` qilib o'zgartirdik) |

### `urls.py` dagi `urlpatterns`

`urlpatterns` — bu URL manzillar ro'yxati. Har bir `path()` funksiyasi bitta URL va unga mos view'ni bog'laydi:

```python
urlpatterns = [
    path('admin/', admin.site.urls),  # /admin/ → admin panel
]
```

---

## 3-HAFTA — Django modellari

### 1-topshiriq: ORM nima?

**ORM (Object-Relational Mapping)** — bu ma'lumotlar bazasi jadvallari bilan Python obyektlari o'rtasida ko'prik vazifasini bajaruvchi texnologiya. ORM yordamida dasturchi SQL so'rovlar yozish o'rniga, oddiy Python kodi orqali bazadan ma'lumot olishi, qo'shishi, o'zgartirishi va o'chirishi mumkin.

**Nima uchun kerak:**
- SQL tilini bilmasa ham baza bilan ishlash imkoniyati
- Kod o'qilishi osonlashadi va xatolar kamayadi
- SQL injection hujumlaridan avtomatik himoya
- Bazani almashtirish oson (SQLite → PostgreSQL) — Python kodi o'zgarmaydi

```python
# SQL bilan:
# SELECT * FROM fitness_trainer WHERE experience > 3;

# Django ORM bilan (xuddi shu natija):
Trainer.objects.filter(experience__gt=3)
```

### 2-topshiriq: `makemigrations` va `migrate` farqi

| | `makemigrations` | `migrate` |
|---|---|---|
| **Nima qiladi** | Modeldagi o'zgarishlarni aniqlaydi va migratsiya faylini yaratadi | Migratsiya fayllarini bazaga qo'llaydi |
| **Natija** | `migrations/` papkasida yangi `.py` fayl paydo bo'ladi | Bazada jadval yaratiladi yoki o'zgartiriladi |
| **Bazaga tegadimi** | ❌ Yo'q, faqat reja tuzadi | ✅ Ha, bazani o'zgartiradi |

**Oson qilib aytganda:**
- `makemigrations` = **reja tuzish** (arxitektor chizma chizadi)
- `migrate` = **rejani bajarish** (qurilishchilar uy quradi)

> ⚠️ Har doim ketma-ketlikda bajaring: avval `makemigrations`, keyin `migrate`!

```bash
python manage.py makemigrations   # 1. reja
python manage.py migrate          # 2. bajarish
```

### Trainer modeli tuzilishi

```python
class Trainer(models.Model):
    name = models.CharField(max_length=100)         # Ism — matn, 100 belgigacha
    specialty = models.CharField(max_length=100)     # Mutaxassislik (Yoga, Boxing...)
    experience = models.PositiveIntegerField()       # Tajriba yillarda (faqat musbat son)

    def __str__(self):
        return self.name  # Admin panelda obyekt nomini chiroyli ko'rsatadi
```

| Maydon turi | Vazifasi |
|---|---|
| `CharField` | Qisqa matn (max_length ko'rsatish shart) |
| `PositiveIntegerField` | Faqat musbat butun sonlar (0 va undan katta) |
| `__str__` metodi | Obyektni matn sifatida ifodalaydi (admin panelda "Trainer object (1)" o'rniga ism ko'rinadi) |

### Admin panelga ulash

```python
from django.contrib import admin
from .models import Trainer

@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty', 'experience')
```

- `@admin.register(Trainer)` — Trainer modelini admin panelga ro'yxatdan o'tkazadi
- `list_display` — admin paneldagi ro'yxatda qaysi ustunlar ko'rinishini belgilaydi

---

## 4-HAFTA — Django Views va Templates

### 1-topshiriq: View va Template nima?

**View** — foydalanuvchi so'rov yuborganda (masalan, sahifani ochganda) nima ko'rsatilishini hal qiluvchi Python funksiyasi yoki klassi. View ma'lumotni bazadan oladi va templatega uzatadi.

**Template** — foydalanuvchiga ko'rsatiladigan HTML sahifa. Ichida Django template tili (`{% %}`, `{{ }}`) yordamida dinamik ma'lumotlarni chiqarish mumkin.

> **Oddiy misol:** View — oshpaz (taom tayyorlaydi), Template — lagan (taomni chiroyli qilib ko'rsatadi).

### 2-topshiriq: FBV va CBV farqi

| | FBV (Function-Based View) | CBV (Class-Based View) |
|---|---|---|
| **Nima** | Oddiy Python funksiya | Python klassi |
| **Yozish** | Oson, tushunarli | Kod qisqa, lekin biroz murakkab |
| **Qayta ishlatish** | Kod takrorlanishi mumkin | Django tayyor klasslar beradi (`ListView`, `DetailView`) |
| **Qachon ishlatish** | Oddiy sahifalar uchun | CRUD operatsiyalari, standart sahifalar uchun |

```python
# FBV — Function-Based View
def trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'fitness/trainer_list.html', {'trainers': trainers})

# CBV — Class-Based View (xuddi shu natija, lekin qisqaroq)
class TrainerListView(ListView):
    model = Trainer
    template_name = 'fitness/trainer_list.html'
    context_object_name = 'trainers'
```

### Template'da ishlatiladigan teglar

| Teg | Vazifasi | Misol |
|---|---|---|
| `{{ }}` | O'zgaruvchini chiqarish | `{{ trainer.name }}` |
| `{% for %}` | Sikl (ro'yxatni aylanish) | `{% for t in trainers %}...{% endfor %}` |
| `{% if %}` | Shart | `{% if trainers %}...{% else %}...{% endif %}` |
| `{{ forloop.counter }}` | Sikl raqami (1 dan boshlab) | Jadvalda tartib raqami uchun |

---

## 5-HAFTA — Django URLs va Routing

### 1-topshiriq: Path converter nima?

**Path converter** — URL ichida dinamik qiymatni qabul qilish uchun ishlatiladigan maxsus belgi. U URL'dan ma'lumotni olib, view funksiyasiga argument sifatida uzatadi.

Masalan: `path('trainers/<int:pk>/', ...)` — bu "URL'dan butun son ol va uni `pk` nomi bilan view'ga ber" degani.

| Converter | Qabul qiladi | Misol |
|---|---|---|
| `<int:pk>` | Butun son | `/trainers/3/` → `pk=3` |
| `<str:name>` | Matn (slashsiz) | `/trainers/ali/` → `name='ali'` |
| `<slug:slug>` | Slug (harf, son, `-`, `_`) | `/post/my-first-post/` |

### 2-topshiriq: Dinamik URL oddiy URL'dan farqi

**Oddiy (statik) URL** — har doim bitta sahifani ko'rsatadi. Masalan `/trainers/` — barcha trenerlar ro'yxati, har doim bir xil.

**Dinamik URL** — URL ichidagi qiymatga qarab turli sahifalarni ko'rsatadi. Masalan `/trainers/1/` — birinchi trener, `/trainers/2/` — ikkinchi trener.

```python
# Oddiy URL — har doim bir xil sahifa
path('trainers/', views.trainer_list, name='trainer_list')

# Dinamik URL — pk ga qarab har xil sahifa
path('trainers/<int:pk>/', views.trainer_detail, name='trainer_detail')
```

### `{% url %}` template tegi

URL'ni qo'lda yozish o'rniga, `{% url %}` tegi ishlatiladi. Bu kodni yanada ishonchli qiladi — URL o'zgarganda template'larni qo'lda o'zgartirish shart emas:

```html
<!-- ❌ Yomon — URL o'zgarsa buziladi -->
<a href="/trainers/1/">Ali</a>

<!-- ✅ Yaxshi — Django o'zi to'g'ri URL yaratadi -->
<a href="{% url 'trainer_detail' trainer.pk %}">{{ trainer.name }}</a>
```

### `get_object_or_404` nima?

Bazadan obyekt qidiradi — topsa qaytaradi, topmasa avtomatik **404 xato** (sahifa topilmadi) ko'rsatadi. Bu foydalanuvchi noto'g'ri URL kiritganda chiroyli xatolik ko'rsatish uchun kerak.

```python
# Agar pk=999 bo'lgan trener yo'q bo'lsa — 404 xatosi ko'rsatiladi
trainer = get_object_or_404(Trainer, pk=pk)
```

---

## 6-HAFTA — Django Formalar

### 1-topshiriq: Forms moduli nima uchun kerak?

Django'ning `forms` moduli HTML formalarni yaratish, foydalanuvchi kiritgan ma'lumotlarni tekshirish (validatsiya) va bazaga saqlashni osonlashtiradi. Qo'lda HTML `<input>` yozish va har bir maydonni tekshirish o'rniga, Django bularni avtomatik bajaradi — xavfsiz va tez.

### 2-topshiriq: GET va POST farqi

| | GET | POST |
|---|---|---|
| **Maqsad** | Serverdan ma'lumot **so'rash** | Serverga ma'lumot **yuborish** |
| **Qachon** | Sahifani ochganda (bo'sh forma ko'rinadi) | "Saqlash" tugmasini bosganda |
| **Ma'lumot** | URL'da ko'rinadi (`?name=Ali`) | Yashirin yuboriladi |
| **Xavfsizlik** | Parol yubormang! | Maxfiy ma'lumotlar uchun mos |

```python
def trainer_create(request):
    if request.method == 'POST':        # Forma yuborildi
        form = TrainerForm(request.POST)
        if form.is_valid():             # Ma'lumot to'g'rimi?
            form.save()                 # Bazaga saqlash
            return redirect('trainer_list')
    else:                               # GET — sahifani ochish
        form = TrainerForm()            # Bo'sh forma
    return render(request, 'fitness/trainer_form.html', {'form': form})
```

### ModelForm nima?

`ModelForm` — bu model asosida avtomatik forma yaratuvchi klass. Har bir model maydoni uchun mos input yaratadi:

```python
class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ['name', 'specialty', 'experience']
```

| Tushuncha | Vazifasi |
|---|---|
| `is_valid()` | Kiritilgan ma'lumotni tekshiradi (bo'sh emas, to'g'ri tur) |
| `form.save()` | Ma'lumotni bazaga saqlaydi |
| `{% csrf_token %}` | Xavfsizlik tokeni — formada bo'lishi **shart** |
| `form.errors` | Xatoliklar ro'yxati — template'da ko'rsatish mumkin |

---

## 7-HAFTA — Model bog'lanishlari va optimizatsiya

### 1-topshiriq: Model bog'lanishlari (One-to-One, One-to-Many, Many-to-Many)

| Turi | Ma'nosi | Django'da | Misol |
|---|---|---|---|
| **One-to-One** | 1 ta obyekt = 1 ta bog'liq obyekt | `OneToOneField` | Har bir foydalanuvchining **bitta** profili bor |
| **One-to-Many** | 1 ta obyekt = ko'p bog'liq obyektlar | `ForeignKey` | Bitta **Specialty** da ko'p **Trainer**lar |
| **Many-to-Many** | Ko'p ↔ ko'p | `ManyToManyField` | Bitta trener ko'p mashg'ulotlarda, bitta mashg'ulotda ko'p trenerlar |

**Bizning loyihada:** `Trainer` → `Specialty` = **One-to-Many** (`ForeignKey`). Bitta mutaxassislikda (Yoga, Boxing) bir nechta trener ishlashi mumkin.

```python
class Trainer(models.Model):
    specialty = models.ForeignKey(Specialty, on_delete=models.CASCADE)
```

`on_delete=models.CASCADE` — agar `Specialty` o'chirilsa, unga bog'liq barcha trenerlar ham o'chiriladi.

### 2-topshiriq: `select_related` — query optimizatsiya

**Muammo (N+1):** 10 ta trener ro'yxatida har bir trenerning mutaxassisligini olish uchun Django **11 ta** alohida SQL so'rov yuboradi (1 ta trenerlar uchun + 10 ta har birining specialty'si uchun). Bu sekin ishlaydi.

**Yechim:** `select_related('specialty')` bitta **JOIN** so'rovi bilan trener **va** uning mutaxassisligini birga oladi.

```python
# ❌ Sekin — N+1 muammo (11 ta so'rov)
trainers = Trainer.objects.all()

# ✅ Tez — 1 ta so'rov (JOIN bilan)
trainers = Trainer.objects.select_related('specialty').all()
```

> **Qoida:** `select_related` — `ForeignKey` va `OneToOneField` uchun ishlatiladi. `ManyToManyField` uchun esa `prefetch_related` ishlatiladi.

### `__str__` metodi

`__str__` — obyektni matn sifatida ifodalaydi. Admin panelda "Trainer object (1)" o'rniga trener ismi ko'rinadi:

```python
class Trainer(models.Model):
    def __str__(self):
        return self.name   # "Ali" ko'rinadi

class Specialty(models.Model):
    def __str__(self):
        return self.name   # "Yoga" ko'rinadi
```

---

## 8-HAFTA — Django Authentication

### 1-topshiriq: Autentifikatsiya va Session

**Autentifikatsiya** — foydalanuvchining kim ekanligini aniqlash jarayoni. Foydalanuvchi login va parolni kiritadi, Django bazadan tekshiradi va tizimga kiritadi.

**Session** — foydalanuvchi login qilgandan keyin server unga maxsus kalit (session ID) beradi va brauzer cookie'sida saqlaydi. Keyingi so'rovlarda brauzer bu kalitni yuboradi — shuning uchun har safar parol kiritish shart emas. Session vaqt o'tgach yoki logout qilinganda tugaydi.

### 2-topshiriq: `login_required` dekoratori

`@login_required` — view'ni himoyalaydi. Agar foydalanuvchi tizimga **kirmagan** bo'lsa, uni avtomatik ravishda login sahifasiga yo'naltiradi. **Kirgan** bo'lsa — sahifani oddiy ko'rsatadi.

```python
from django.contrib.auth.decorators import login_required

@login_required           # ← shu qator sahifani himoyalaydi
def trainer_list(request):
    ...
```

> Login sahifasining manzili `settings.py` dagi `LOGIN_URL` bilan belgilanadi.

### Autentifikatsiya sozlamalari (`settings.py`)

```python
LOGIN_URL = 'login'                    # Login sahifasi manzili
LOGIN_REDIRECT_URL = 'trainer_list'    # Login'dan keyin qayerga o'tish
LOGOUT_REDIRECT_URL = 'login'          # Logout'dan keyin qayerga o'tish
```

### Autentifikatsiya URL'lari

| URL | View | Vazifasi |
|---|---|---|
| `/login/` | `LoginView` (Django tayyor) | Tizimga kirish |
| `/logout/` | `LogoutView` (Django tayyor) | Tizimdan chiqish |
| `/register/` | `register()` (biz yozdik) | Yangi akkount yaratish |

### `UserCreationForm`

Django'ning tayyor ro'yxatdan o'tish formasi — username va parol maydonlarini yaratadi, parolni tekshiradi (kuchli parolmi), va foydalanuvchini bazaga saqlaydi:

```python
from django.contrib.auth.forms import UserCreationForm

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()       # Foydalanuvchini yaratish
            login(request, user)     # Avtomatik tizimga kiritish
            return redirect('trainer_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
```

---

## 9-HAFTA — Django Middleware

### 1-topshiriq: Middleware nima?

**Middleware** — har bir HTTP so'rov va javob o'rtasida ishlaydigan "qatlam" (filtr). So'rov serverga kelganda view'ga yetguncha barcha middleware'lardan o'tadi, javob qaytganda esa teskari tartibda o'tadi.

```
Brauzer → Security → Session → Common → CSRF → Auth → View
Brauzer ← Security ← Session ← Common ← CSRF ← Auth ← View
```

Middleware umumiy vazifalarni bajaradi: xavfsizlik tekshirish, sessiya boshqarish, foydalanuvchini aniqlash va boshqalar.

### 2-topshiriq: `CsrfViewMiddleware` vazifasi

`CsrfViewMiddleware` — **CSRF (Cross-Site Request Forgery)** hujumidan himoya qiladi. Zararli sayt foydalanuvchi nomidan POST so'rov yuborishiga yo'l qo'ymaydi. Har bir POST formada maxsus token bo'lishi kerak (`{% csrf_token %}`). Token bo'lmasa yoki noto'g'ri bo'lsa — Django so'rovni **403 Forbidden** bilan rad qiladi.

### `MIDDLEWARE` ro'yxatidagi har bir qator

| # | Middleware | Vazifasi |
|---|---|---|
| 1 | `SecurityMiddleware` | HTTPS yo'naltirishlar, xavfsizlik HTTP headerlari |
| 2 | `SessionMiddleware` | Session (foydalanuvchi sessiyasi) yaratish va boshqarish |
| 3 | `CommonMiddleware` | URL oxiridagi slash `/` qo'shish, `APPEND_SLASH` |
| 4 | `CsrfViewMiddleware` | CSRF hujumidan himoya — POST so'rovlarda token tekshiradi |
| 5 | `AuthenticationMiddleware` | `request.user` ni har bir so'rovga biriktiradi |
| 6 | `MessageMiddleware` | Flash xabarlar tizimi (muvaffaqiyat, xato xabarlari) |
| 7 | `XFrameOptionsMiddleware` | Sahifani boshqa saytda iframe ichida ko'rsatishni taqiqlaydi |

### Custom Middleware yaratish

```python
# fitness/middleware.py
import time

class TimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response    # keyingi middleware yoki view

    def __call__(self, request):
        start = time.time()                 # So'rov kelganda — vaqtni belgilab ol
        response = self.get_response(request)  # View'ni chaqir
        duration = time.time() - start      # Qancha vaqt ketganini hisoblash
        print(f"[TimingMiddleware] {request.method} {request.path} — {duration:.3f}s")
        return response
```

Uni `settings.py` dagi `MIDDLEWARE` ro'yxatiga qo'shish:
```python
MIDDLEWARE = [
    ...
    'fitness.middleware.TimingMiddleware',   # eng oxirga qo'shamiz
]
```

---

## 10-HAFTA — Django Static Files

### 1-topshiriq: Static fayllar nima?

**Static fayllar** — bu CSS, JavaScript, rasmlar, videolar kabi o'zgarmas fayllar. Ular serverda saqlanadi va brauzerga yuboriladi sahifani bezash uchun. Django ularni `{% static %}` teg orqali topadi va to'g'ri yo'lni beradi.

### 2-topshiriq: `STATICFILES_DIRS` nima uchun kerak?

`STATICFILES_DIRS` — Django'ga loyiha darajasidagi umumiy static fayllar joylashgan papkalarni ko'rsatadi. Standart holda Django faqat har bir app ichidagi `static/` papkani qidiradi. Agar umumiy (loyiha darajasida) `static/` papka bo'lsa — shu sozlamaga yozish kerak.

```python
# settings.py
STATIC_URL = 'static/'                      # URL prefiksi
STATICFILES_DIRS = [BASE_DIR / 'static']     # Qo'shimcha papkalar
```

### Static fayllar bilan ishlash

#### 1. Template'da `{% load static %}` yozish (fayl boshida)

```html
{% load static %}
```

#### 2. CSS ulash

```html
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```

#### 3. Rasm ko'rsatish

```html
<img src="{% static 'images/me.jpg' %}" alt="Mening suratim">
<img src="{% static 'images/jdu_logo.png' %}" alt="JDU logotipi">
```

#### 4. Video ko'rsatish

```html
<video controls>
    <source src="{% static 'videos/intro.mp4' %}" type="video/mp4">
</video>
```

### Static papka tuzilishi

```
static/
├── css/
│   └── style.css        ← barcha stillar
├── images/
│   ├── me.jpg           ← shaxsiy surat
│   └── jdu_logo.png     ← JDU logotipi
└── videos/
    └── intro.mp4        ← qisqa video
```

> ⚠️ **Muhim:** `{% static %}` ishlatmasdan to'g'ridan-to'g'ri yo'l yozish (`/static/css/style.css`) noto'g'ri — `STATIC_URL` o'zgarganda buziladi.

---

## 11-HAFTA — Django File Uploads

### 1-topshiriq: FileField va ImageField farqi

| Xususiyat | `FileField` | `ImageField` |
|---|---|---|
| **Fayl turlari** | Har qanday fayl (PDF, Word, ZIP, MP3 va h.k.) | Faqat rasmlar (JPEG, PNG, GIF, WEBP va h.k.) |
| **Qo'shimcha tekshiruv** | Faqat fayl bor-yo'qligini tekshiradi | Fayl haqiqatan ham rasm ekanligini validatsiya qiladi |
| **Kutubxona talabi** | Qo'shimcha kutubxona talab qilmaydi | `Pillow` kutubxonasi o'rnatilgan bo'lishi shart (`pip install Pillow`) |

### 2-topshiriq: `MEDIA_URL` va `MEDIA_ROOT`

- **`MEDIA_ROOT`** — Foydalanuvchilar tomonidan yuklangan fayllar saqlanadigan diskdagi **mutloq papka yo'li**. Masalan: `BASE_DIR / 'media'`.
- **`MEDIA_URL`** — Brauzer orqali yuklangan fayllarga murojaat qilish uchun **URL prefiksi**. Masalan: `'/media/'`.

```python
# settings.py
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

Ishlab chiqish (development) jarayonida rasmlarni brauzerda ochish uchun `urls.py` ga quyidagilar qo'shiladi:
```python
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### 3-topshiriq: Modelda ImageField ishlatish

```python
class Trainer(models.Model):
    ...
    image = models.ImageField(upload_to='trainers/', null=True, blank=True)
```
- `upload_to='trainers/'` — rasmlar `media/trainers/` jildiga joylashadi.

### 4-topshiriq: Formada fayl yuklash qoidalari

1. **HTML formada `enctype` ko'rsatilishi shart:**
   ```html
   <form method="POST" enctype="multipart/form-data">
       {% csrf_token %}
       {{ form.as_p }}
       <button type="submit">Saqlash</button>
   </form>
   ```
2. **View'da `request.FILES` qabul qilinishi shart:**
   ```python
   form = TrainerForm(request.POST, request.FILES)
   ```

### 5-topshiriq: Faylni template'da ko'rsatish

Rasm mavjudligini tekshirib, `.url` xususiyati orqali chiqariladi:
```html
{% if trainer.image %}
    <img src="{{ trainer.image.url }}" alt="{{ trainer.name }}">
{% endif %}
```

---

## 12-HAFTA — Django REST Framework (DRF)

### 1-topshiriq: API nima va nima uchun kerak?

**API (Application Programming Interface)** — dasturlar yoki tizimlar o'rtasida ma'lumot almashish uchun mo'ljallangan interfeys. Veb-dasturlashda REST API orqali server HTML sahifa o'rniga strukturaviy formatda (odatda **JSON**) ma'lumot qaytaradi.

**Nima uchun kerak:**
- Bitta backend orqali ham veb-sayt (Frontend — React, Vue), ham mobil ilovalar (iOS, Android), ham boshqa xizmatlarga ma'lumot uzatish mumkin.
- Frontend va Backend qismlarini mustaqil rivojlantirish imkonini beradi.

### 2-topshiriq: Serializer nima va qanday vazifani bajaradi?

**Serializer (Serializator)** — murakkab Python ma'lumotlarini (masalan, Django model obyektlari, QuerySet'lar) osonlikcha JSON formatiga aylantirib beruvchi (serialization), hamda tashqaridan kelayotgan JSON ma'lumotlarni tekshirib (validatsiya) Python obyektlariga o'giruvchi (deserialization) vosita.

```
Model obyekti (Python) ──(Serialization)──> JSON ma'lumot (Brauzer/Mobil)
JSON ma'lumot (So'rov) ──(Deserialization)──> Validatsiya ──> Model obyekti (Baza)
```

### 3-topshiriq: DRF o'rnatish

```bash
pip install djangorestframework
```

`settings.py` da:
```python
INSTALLED_APPS = [
    ...
    'rest_framework',
    'fitness',
]
```

### 4-topshiriq: Serializer va ViewSet

`fitness/serializers.py`:
```python
from rest_framework import serializers
from .models import Trainer

class TrainerSerializer(serializers.ModelSerializer):
    specialty_name = serializers.CharField(source='specialty.name', read_only=True)

    class Meta:
        model = Trainer
        fields = ['id', 'name', 'specialty', 'specialty_name', 'experience', 'image']
```

`fitness/views.py`:
```python
from rest_framework import viewsets
from .models import Trainer
from .serializers import TrainerSerializer

class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.select_related('specialty').all()
    serializer_class = TrainerSerializer
```

- `ModelViewSet` — to'liq CRUD (GET ro'yxat, GET detail, POST yaratish, PUT/PATCH tahrirlash, DELETE o'chirish) amallarini avtomatik ta'minlaydi.

### 5-topshiriq: Router va Endpointlar

`fitness_app/urls.py`:
```python
from rest_framework.routers import DefaultRouter
from fitness import views

router = DefaultRouter()
router.register('fitness', views.TrainerViewSet)

urlpatterns = [
    ...
    path('api/', include(router.urls)),
]
```

Hosil bo'lgan asosiy endpointlar:
- `GET /api/fitness/` — Barcha trenerlar ro'yxatini JSON ko'rinishida olish
- `POST /api/fitness/` — Yangi trener yaratish
- `GET /api/fitness/<id>/` — Bitta trener ma'lumotlarini olish
- `PUT /api/fitness/<id>/` — Trener ma'lumotlarini to'liq yangilash
- `PATCH /api/fitness/<id>/` — Trenerning ayrim maydonlarini qisman yangilash
- `DELETE /api/fitness/<id>/` — Trenerni o'chirish

---

## 13-HAFTA — Django'da testlash (pytest)

### 1-topshiriq: Nima uchun test yozamiz? (Afzalliklari)

1. **Regressiya (xatolik qaytalanishi)ning oldini olish:** Yangi funksionallik qo'shganda yoki kodni refaktoring qilganda, mavjud qismlar buzilib qolmaganini avtomatik tekshirib turadi.
2. **Ishonch va vaqtni tejash:** Har safar loyihani brauzerda qo'lda bosib chiqish o'rniga, yuzlab tekshiruvlarni 1–2 soniya ichida avtomatik o'tkazish imkonini beradi.
3. **Kod sifatini oshirish:** Test yozish dasturchini kodni modulli, tushunarli va toza arxitekturada loyihalashga undaydi.

### 2-topshiriq: pytest asoslari

- **`assert`** — Python'ning standart tekshiruv kalit so'zi. U berilgan ifoda `True` yoki `False` ekanligini baholaydi. Agar shart bajarilmasa (`False`), test xatolik (`AssertionError`) bilan to'xtaydi.
  ```python
  assert trainer.name == "Ali"
  assert response.status_code == 200
  ```
- **`@pytest.mark.django_db`** — pytest-django markeri. Test funksiyasiga vaqtinchalik test ma'lumotlar bazasiga kirish va unda yozuvlar yaratish (read/write) ruxsatini beradi. Test tugagach, test ma'lumotlari avtomatik tozalanadi.

### 3-topshiriq: pytest sozlash

O'rnatish:
```bash
pip install pytest pytest-django
```

Loyiha ildizida `pytest.ini` fayli:
```ini
[pytest]
DJANGO_SETTINGS_MODULE = fitness_app.settings
python_files = tests.py test_*.py *_tests.py
```

### 4-topshiriq: Model testi (`fitness/test_models.py`)

```python
import pytest
from fitness.models import Trainer, Specialty

@pytest.mark.django_db
def test_trainer_create():
    specialty = Specialty.objects.create(name="Yoga")
    trainer = Trainer.objects.create(name="Ali", specialty=specialty, experience=5)

    assert trainer.name == "Ali"
    assert trainer.specialty.name == "Yoga"
    assert trainer.experience == 5
    assert str(trainer) == "Ali"
```

### 5-topshiriq: View testi va ishga tushirish (`fitness/test_views.py`)

`client` fixture — Django'ning test mijozi bo'lib, serverni ishga tushirmasdan so'rovlar yuborish imkonini beradi.

```python
import pytest

@pytest.mark.django_db
def test_login_page_status_code(client):
    response = client.get('/login/')
    assert response.status_code == 200

@pytest.mark.django_db
def test_api_fitness_list(client):
    response = client.get('/api/fitness/')
    assert response.status_code == 200
```

Testlarni ishga tushirish:
```bash
pytest
```
Natija:
```
collected 5 items
fitness\test_models.py .                                                 [ 20%]
fitness\test_views.py ....                                               [100%]
============================== 5 passed in 0.66s ==============================
```

---

## 14-HAFTA — Kichik loyiha yaratish

### 1-topshiriq: Git branch nima uchun kerak?

**Git branch (tarmoq)** — asosiy barqaror kodga (`main`) tegmasdan turib, yangi funksionallik ustida ishlash yoki xatolarni tuzatish uchun yaratiladigan alohida ishchi yo'nalishdir. Bir nechta dasturchi bir vaqtning o'zida bir-biriga xalaqit bermasdan turli vazifalarni parallel bajarishi va ish tayyor bo'lgach `main` tarmoqqa birlashtirishi (`merge`) mumkin.

### 2-topshiriq: `.gitignore` nima uchun kerak va bo'lmasa nima bo'ladi?

**`.gitignore`** — Git kuzatmasligi va GitHub'ga yuklamasligi kerak bo'lgan fayl va papkalar (`env/`, `db.sqlite3`, `__pycache__/`, `.env`, `media/`) ro'yxati yoziladigan fayl. Agar `.gitignore` bo'lmasa, minglab keraksiz kutubxona fayllari (`env/`) repository'ni to'ldirib yuboradi, shaxsiy ma'lumotlar bazasi (`db.sqlite3`) yoki maxfiy parollar/kalitlar (`.env`) hammaga oshkor bo'lib qoladi.

### 3-topshiriq: Fitnes klub tizimi loyiha rejasi

- **Modellar (`fitness/models.py`):**
  1. `Specialty` — mutaxassisliklar (`name`)
  2. `Trainer` — trenerlar (`name`, `specialty` → `ForeignKey`, `experience`, `image`)
  3. `Member` — klub a'zolari (`name`, `phone`, `email`, `membership_type`, `trainer` → `ForeignKey`, `joined_at`)
  4. `Session` — mashg'ulotlar (`title`, `trainer` → `ForeignKey`, `members` → `ManyToManyField`, `date`, `time`, `duration_minutes`, `description`)
- **Sahifalar:** Bosh sahifa (`/`), Trenerlar, A'zolar va Mashg'ulotlar uchun to'liq CRUD (ro'yxat, detail, qo'shish, tahrirlash, o'chirish), Autentifikatsiya (`/login/`, `/logout/`, `/register/`) va DRF API (`/api/fitness/`, `/api/members/`, `/api/sessions/`).
- **Foydalanuvchi rollari:**
  - *Mehmon:* bosh sahifa va login/register sahifalariga kiradi.
  - *Tizimga kirgan foydalanuvchi:* `@login_required` bilan himoyalangan barcha CRUD sahifalaridan foydalanadi.
  - *Admin (Superuser):* `/admin/` orqali barcha ma'lumotlarni to'liq nazorat qiladi.

---

## 15-HAFTA — Yakuniy loyiha (Taqdimotga tayyorgarlik)

> **Loyiha:** Fitnes Klub Tizimi (`fitness_app` / `fitness`) — Variant №12

### ✅ Barcha talablar va bonuslar tekshiruvi

| Talab / Bonus | Holat | Loyihada qayerda |
|---|:---:|---|
| Kamida 2 ta bog'liq model (`ForeignKey`) | ✅ | `Trainer` → `Specialty`, `Member` → `Trainer`, `Session` → `Trainer` & `Member` (`ManyToMany`) |
| To'liq CRUD (ro'yxat, detail, qo'shish, tahrirlash, o'chirish) | ✅ | `Trainer`, `Member`, `Session` modellarining barchasi uchun |
| Kamida bitta forma (`ModelForm`) | ✅ | `TrainerForm`, `MemberForm`, `SessionForm` (`fitness/forms.py`) |
| Autentifikatsiya (`register`, `login`/`logout`, `@login_required`) | ✅ | `/login/`, `/logout/`, `/register/` + `@login_required` |
| Barcha modellar admin panelda | ✅ | `SpecialtyAdmin`, `TrainerAdmin`, `MemberAdmin`, `SessionAdmin` |
| Git + GitHub + `.gitignore` | ✅ | `https://github.com/GAMaksim/djangotasks.git` |
| ⭐ **+1 Bonus:** DRF API | ✅ | `/api/fitness/`, `/api/members/`, `/api/sessions/` (`ModelViewSet`) |
| ⭐ **+1 Bonus:** `pytest` testlari | ✅ | 11 ta test (`test_models.py`, `test_views.py`) |
| ⭐ **+1 Bonus:** Static fayllar va dizayn | ✅ | `static/css/style.css`, rasmlar va video galereya |

---

### 🎤 Taqdimot rejasi (5–7 daqiqa)

1. **Kirish (30 soniya):**
   - Loyiha mavzusi: **Fitnes Klub Boshqaruv Tizimi** (Variant №12).
   - Texnologiyalar: Django 5.2, SQLite, Django REST Framework, Pillow, pytest, HTML/CSS.
2. **Loyiha tuzilishi (1 daqiqa):**
   - `fitness_app/` — asosiy loyiha sozlamalari (`settings.py`, `urls.py`).
   - `fitness/` — asosiy ilova: 4 ta bog'liq model (`Specialty`, `Trainer`, `Member`, `Session`), formalar (`ModelForm`), custom middleware (`TimingMiddleware`), DRF serializer/viewset, pytest testlari.
3. **Jonli namoyish (3 daqiqa):**
   - Bosh sahifa (`/`) — statistika kartalari va yaqin mashg'ulotlar.
   - Himoyalangan sahifaga kirib ko'rsatish (`/trainers/`) → login sahifasiga yo'naltirish → login/register qilish.
   - CRUD: yangi trener/a'zo/mashg'ulot qo'shish, detail sahifasini ochish, tahrirlash va o'chirish.
   - Admin panel (`/admin/`) va DRF Browsable API (`/api/fitness/`).
4. **Eng katta qiyinchilik va yechim (1 daqiqa):**
   - *1-qiyinchilik:* `Trainer.specialty` maydonini oddiy `CharField` dan `ForeignKey(Specialty)` ga o'tkazishda eski matnli yozuvlar (`"Yoga"`) `IntegrityError` berdi. **Yechim:** Eski ma'lumotlarni tozalab, yangi migratsiya qo'llandi va `select_related('specialty')` bilan N+1 muammosi bartaraf etildi.
   - *2-qiyinchilik:* Django 5 da `/logout/` havolasi `HTTP 405` xato berdi. **Yechim:** Django 5 xavfsizlik talabiga ko'ra logout tugmasi `POST` metodi va `{% csrf_token %}` bilan forma ko'rinishiga o'tkazildi.
5. **Savol-javob (1 daqiqa):**
   - *Nega `select_related` ishlatdingiz?* — N+1 SQL so'rov muammosini oldini olib, bitta JOIN so'rovda ma'lumot olish uchun.
   - *`ModelForm` ning afzalligi?* — Model maydonlaridan avtomatik forma va validatsiya yaratadi.
   - *`.gitignore` nima uchun kerak?* — `env/`, `db.sqlite3`, `media/` va kesh fayllar GitHub'ga yuklanib ketmasligi uchun.
