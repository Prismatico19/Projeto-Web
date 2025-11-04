from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    #Area de ADM, não é inportante
    path("admin/", admin.site.urls),

    #core (páginas e torneios)
    path("", include("core.urls", namespace="core")),

    #usuarios (login, registro, perfil)
    path("", include("usuarios.urls", namespace="usuarios")),
    
    
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


