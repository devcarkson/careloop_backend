from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/auth/', include('accounts.urls')),
    path('api/v1/onboarding/', include('onboarding.urls')),
    path('api/v1/customers/', include('customers.urls')),
    path('api/v1/feedback/', include('feedback.urls')),
    path('api/v1/birthdays/', include('birthdays.urls')),
    path('api/v1/dashboard/', include('dashboard.urls')),
    path('api/v1/settings/', include('settings_app.urls')),
]

if settings.DEBUG:
    urlpatterns += static('/static/', document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)