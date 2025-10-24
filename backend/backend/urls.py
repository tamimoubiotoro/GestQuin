
from django.contrib import admin
from django.urls import path , include
from django.http import HttpResponse
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('api/stocks/', include('stocks.urls')),
    path('api/factures/', include('factures.urls')),
    path('api/gestion_personnel/', include('gestion_personnel.urls')),
    path('api/ventes/', include('ventes.urls')),
    path('api/finances/', include('finances.urls')),
    path('api/relation_commercial/', include('relation_commercial.urls')),
    path('', lambda request: HttpResponse("Bienvenue sur l'API !")),  # Ajout d'une route racine simple
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
]
