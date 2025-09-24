from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('cineboard/', include('CineBoard.urls', namespace='cineboard')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/', include('Users.urls')),
    path('', RedirectView.as_view(pattern_name='cineboard:movie_list', permanent=False)),
]
