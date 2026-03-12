from django.urls import path
from AdminApp import views


urlpatterns=[
    path('index_page/',views.index_page,name="index_page"),
    path('add_category/',views.add_category,name="add_category"),
    path('save_category/', views.save_category, name="save_category"),
    path('display_category/', views.display_category, name="display_category"),
    path('edit_category/<int:edit_id>/',views.edit_category,name="edit_category"),
path('update_category/<int:update_id>/',views.update_category,name="update_category"),
path('delete_category/<int:delete_id>/',views.delete_category,name="delete_category"),

    path('add_product/',views.add_product,name="add_product"),
    path('save_product/',views.save_product,name="save_product"),
    path('display_products/', views.display_products, name="display_products"),
    path('edit_products/<int:edits_id>/',views.edit_products,name="edit_products"),
path('update_products/<int:updated_id>/',views.update_products,name="update_products"),
path('delete_products/<int:deletedd_id>/',views.delete_products,name="delete_products"),

    path('admin_login_page/',views.admin_login_page,name="admin_login_page"),
    path('admin_login/',views.admin_login,name="admin_login"),
    path('admin_logout/',views.admin_logout,name="admin_logout"),

    path('display_contact/',views.display_contact,name="display_contact"),
    path('Add_service/',views.Add_service,name="Add_service"),
    path('save_service/',views.save_service,name="save_service"),
    path('order_details/',views.order_details,name="order_details"),
    path('cart_details/',views.cart_details,name="cart_details")


]