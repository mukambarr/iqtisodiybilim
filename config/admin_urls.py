from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path


class AdminLogoutView(LogoutView):

  def get_redirect_url(self):
    return '/'

  def get_success_url(self):
    return '/'


urlpatterns = [
    path('', admin.site.urls),
    path('logout/', AdminLogoutView.as_view(), name='admin_logout'),
]

handler404 = 'config.errors.custom_page_not_found_view'
