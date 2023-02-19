from django.urls import path
from django.conf import settings
from django.conf.urls.static import static


from . import views


app_name = 'SecretSantaApp'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Group page
    path('group/<slug:group_id>/', views.group, name='group'),
    # Start action
    path('start/<slug:group_id>/', views.start, name='start'),
    # Join action
    path('join/<slug:group_id>/', views.join, name='join'),
    # Register action
    path('register/<slug:group_id>/', views.register, name='register'),
    # Login action
    path('login/', views.login_view, name='login'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
