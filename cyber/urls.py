from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', include('core.urls')),
    path('', include('emergency.urls')),
    path('items/',include('item.urls')),
    path('dashboard/',include('dashboard.urls')),
    path('inbox/', include('conversation.urls')), 
    path('toolkit/', include('toolkit.urls')),
    path('admin/', admin.site.urls),
    path('tips/', include('tips.urls')),
    path('courses/', include('courses.urls')),
    path('gadgets/', include('gadgets.urls')),
    path('emergency', include('emergency.urls')),
    path('chatbot/', include('chatbot.urls'))
] +static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)