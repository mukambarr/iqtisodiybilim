from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
<<<<<<< HEAD
    *([path('admin/', admin.site.urls)] if settings.DEBUG else []),
=======
    # path('admin/', admin.site.urls),
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c

    path('', include('apps.user.urls')),
    path('', include('apps.category.urls')),
    path('', include('apps.contact.urls')),
    path('', include('apps.article.urls')),
]

# if settings.DEBUG:
#     urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# else:
#     urlpatterns += [re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT})]
#     urlpatterns += [re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT})]

<<<<<<< HEAD
handler404 = 'config.errors.custom_page_not_found_view'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
=======
handler404 = 'config.errors.custom_page_not_found_view'
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
