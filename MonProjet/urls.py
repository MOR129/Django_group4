from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('evenement.urls', namespace='evenement')),
    path('utilisateur/', include('utilisateur.urls', namespace='utilisateur')),
    path('inscription/', include('inscription.urls', namespace='inscription')),
    path('accounts/', include('django.contrib.auth.urls')),
    path("inscription/", include("inscription.urls", namespace="inscription")),


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
