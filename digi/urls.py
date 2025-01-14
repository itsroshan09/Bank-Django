from django.urls import path
from digi import views

urlpatterns = [
    path("", views.index, name='home'),
    path("login/", views.login, name="login"),
    path("logoutUser/", views.logoutUser, name="logoutUser"),
    path("register/", views.register, name="register"),
    path("sendmoney/", views.sendmoney, name="sendmoney"),
    path("deposite/", views.deposite, name="deposite"),
    path("withdraw/", views.withdraw, name="withdraw"),
    path("transaction/", views.transaction, name="transaction"),
    path("userinfo/", views.userinfo, name="userinfo"),
]
