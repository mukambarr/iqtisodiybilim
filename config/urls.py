from django.contrib import admin
from django.urls import path, include, re_path

from django.views.generic.base import RedirectView

from django.conf import settings

from django.views.static import serve
from django.conf.urls.static import static


urlpatterns = [
    path(
        'admin-panel/',
        admin.site.urls),
    path(
        'favicon.ico',
        RedirectView.as_view(
            url=settings.STATIC_URL +
            'img/favicon.ico')),
    path(
        '',
        include('apps.user.urls')),
    path(
        '',
        include('apps.category.urls')),
    path(
        '',
        include('apps.contact.urls')),
    path(
        '',
        include('apps.article.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL,
                          document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)

    urlpatterns += [re_path(r'^static/(?P<path>.*)$',
                            serve, {'document_root': settings.STATIC_ROOT})]
    urlpatterns += [re_path(r'^media/(?P<path>.*)$',
                            serve, {'document_root': settings.MEDIA_ROOT})]

handler404 = 'config.errors.page_not_found_view'
