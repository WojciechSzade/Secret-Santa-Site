from django.urls import path
from django.conf import settings
from django.conf.urls.static import static


from . import views


app_name = 'SecretSantaApp'
urlpatterns = [
    # Home page
    path('', views.index.as_view(), name='index'),
    # Group page
    path('group/<slug:group_id>/', views.group.as_view(), name='group'),
    # Start action
    path('start/<slug:group_id>/', views.start.as_view(), name='start'),
    # Join action
    path('join/<slug:group_id>/', views.join.as_view(), name='join'),
    # Register action
    path('register/<slug:group_id>/', views.register.as_view(), name='register'),
    # Login action
    path('login/', views.login_view.as_view(), name='login'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
