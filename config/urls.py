
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from django.shortcuts import redirect
from django.views.generic import RedirectView


urlpatterns = [

    # Admin Panel
    path('admin/', admin.site.urls),

    # Home Page
    path(
        '',
        RedirectView.as_view(
            url='/accounts/login/',
            permanent=False
        ),
        name='home'
    ),

    # Accounts
    path('accounts/', include('accounts.urls')),

    # Marketplace
    path('marketplace/', include('marketplace.urls')),

    # Orders
    path('orders/', include('orders.urls')),

    # Suppliers
    path('suppliers/', include('suppliers.urls')),

    # Farm Help
    path('farmhelp/', include('farmhelp.urls')),

    # Weather
    path('weather/', include('weather.urls')),

    # Payments
    path('payments/', include('payments.urls')),

    # Notifications
    path('notifications/', include('notifications.urls')),

    # Chat
    path('chat/', include('chat.urls')),

    # Social Login (Google / Facebook)
    path('accounts/', include('allauth.urls')),
    
     # set language 
    path('i18n/', include('django.conf.urls.i18n')),

]


# --------------------------------------------------
# MEDIA FILE CONFIGURATION
# --------------------------------------------------

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
