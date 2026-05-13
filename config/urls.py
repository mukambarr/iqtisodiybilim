from django.contrib import admin
from django.urls import path, include
from .errors import PageNotFoundView

urlpatterns = [
    path('admin-dashboard/', admin.site.urls),

    path('', include('user.urls')),
    path('', include('category.urls')),
    path('', include('contact.urls')),
    path('', include('article.urls'))
]

handler404 = PageNotFoundView.as_view()
