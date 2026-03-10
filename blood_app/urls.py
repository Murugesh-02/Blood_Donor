from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('',views.index, name = 'index'),
    path('home/', views.home, name='home'),
    path('register/',views.register,name='register'),
    path('login/',views.user_login,name='login'),
    path('add/', views.add_donor, name='add_donor'),
    path('update/<int:id>/',views.update_donor,name='update_donor'),
    path('delete/<int:id>',views.delete_donor,name='delete_donor'),
    path('user/',views.user_dashboard , name='user_dashboard'),
    path('logout/', LogoutView.as_view(next_page='/login/'), name='logout'),

]