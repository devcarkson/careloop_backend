from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/onboarding/', include('onboarding.urls')),
    path('api/customers/', include('customers.urls')),
    path('api/feedback/', include('feedback.urls')),
    path('api/birthdays/', include('birthdays.urls')),
    path('api/dashboard/', include('dashboard.urls')),
    path('api/settings/', include('settings_app.urls')),
]

if settings.DEBUG:
    urlpatterns += static('/static/', document_root=settings.STATIC_ROOT)