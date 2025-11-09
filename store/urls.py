from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('sell_to_us/',views.sell_to_us,name='sell_to_us'),
    path('login/',views.login,name="login"),
    path('signup/',views.signup,name="signup"),
    path('logout/',views.logout,name="logout"),
    path('password_reset/', 
         auth_views.PasswordResetView.as_view(template_name='auth/password_reset.html'), 
         name='password_reset'),
    path('password_reset_done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='auth/password_reset_done.html'), 
         name='password_reset_done'),
    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='auth/password_reset_confirm.html'), 
         name='password_reset_confirm'),
    path('reset/done/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='auth/password_reset_complete.html'), 
         name='password_reset_complete'),
    path('book/<int:pk>',views.book,name='book'),
    path('category/<str:foo>',views.category,name='category'),
    path('newslatter/',views.newslatter,name='newslatter'),
    path('allbooks/',views.allbooks,name='allbooks'),
    path('Catalogues/',views.Catalogues,name='Catalogues'),
    path('blog/',views.blog,name='blog'),
    path('search/',views.search,name='search'),

]
