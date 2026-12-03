from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from fitness import views

router = DefaultRouter()
router.register('fitness', views.TrainerViewSet)
router.register('members', views.MemberViewSet)
router.register('sessions', views.SessionViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('fitness.urls')),

    # REST API (DRF)
    path('api/', include(router.urls)),

    # Autentifikatsiya
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
