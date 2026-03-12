from django.urls import path
from Webapp import views

urlpatterns=[
    path('home_page/',views.home_page,name="home_page"),
    path('about_page/',views.about_page,name="about_page"),
    path('checkout_page/',views.checkout_page,name="checkout_page"),
    path('contact_page/',views.contact_page,name="contact_page"),
    path('cart_page/',views.cart_page,name="cart_page"),
    path('bestseller_page/',views.bestseller_page,name="bestseller_page"),
    path('shop_page/',views.shop_page,name="shop_page"),
    path('filtered_page/<cat_name>/',views.filtered_page,name="filtered_page"),
    path('single_products/<int:pro_id>/',views.single_products,name="single_products"),
    path('signin_signup/',views.signin_signup,name="signin_signup"),
    path('save_registration/',views.save_registration,name="save_registration"),
    path('userlogin/',views.userlogin,name="userlogin"),
    path('userlogout/',views.userlogout,name="userlogout"),
    path('contact_register_save/',views.contact_register_save,name="contact_register_save"),
    path('help_now/',views.help_now,name="help_now"),
    path('support_now/',views.support_now,name="support_now"),
    path('save_to_cart/',views.save_to_cart,name="save_to_cart"),
    path('delete_cart/<int:delts_id>',views.delete_cart,name="delete_cart"),
    path('save_checkout/',views.save_checkout,name="save_checkout"),
    path('payment_page/',views.payment_page,name="payment_page"),


]