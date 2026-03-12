from django.contrib.auth import authenticate
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect
from django.template.defaultfilters import title
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from Webapp.models import contactDb, Checkout_submitDb, CartDb
from django.contrib import messages

from AdminApp.models import CategoryDB, ProductDB, Service


# Create your views here.

def index_page(request):
    category=CategoryDB.objects.count()
    product=ProductDB.objects.count()
    return render(request,"dashbord_index.html",{'category':category ,'product':product})

def add_category(request):
    return render(request,"add_categorypage.html")

def save_category(request):
    if request.method=="POST":
        name=request.POST.get("name1")
        description=request.POST.get("description1")
        images=request.FILES["pimage"]
        obj=CategoryDB(Category_Name=name,Category_description=description,
                        category_phto=images)
        obj.save()
        messages.success(request,"Data Created Succesfully")
        return redirect('add_category')

def display_category(request):
    displays=CategoryDB.objects.all()
    return render(request,"display_catgory.html",{'displays':displays})

def edit_category(request,edit_id):
    edits=CategoryDB.objects.get(id=edit_id)
    return render(request,"edit_category.html",{'edits':edits})

def update_category(request,update_id):
    if request.method=="POST":
        name=request.POST.get("name1")
        description=request.POST.get("description1")
        try:
            img=request.FILES["pimage"]
            fs=FileSystemStorage()
            file=fs.save(img.name, img)
        except MultiValueDictKeyError:
            file=CategoryDB.objects.get(id=update_id).category_phto
        CategoryDB.objects.filter(id=update_id).update(Category_Name=name,Category_description=description,
                        category_phto=file)
        messages.success(request,'Updated Successfully')
        return redirect('display_category')

def delete_category(request,delete_id):
    delets=CategoryDB.objects.filter(id=delete_id)
    delets.delete()
    messages.success(request,"Deleted successfully")
    return redirect('display_category')



    # ------------Product------------

def add_product(request):
    categories = CategoryDB.objects.all()
    return render(request, "add_productpage.html", {'categories': categories})

def save_product(request):
    if request.method=="POST":
        cname=request.POST.get("cname01")
        pname=request.POST.get("product_name01")
        prices=request.POST.get("price01")
        s_desc=request.POST.get("description01")
        d_desc=request.POST.get("description001")
        brands=request.POST.get("brandname01")
        img1=request.FILES["productimage1"]
        img2 = request.FILES["productimage2"]
        img3 = request.FILES["productimage3"]
        obj01=ProductDB(category_name=cname,product_name=pname,price=prices,short_desc=s_desc,detail_desc=d_desc,
                        brand=brands,image1=img1,image2=img2,image3=img3)
        obj01.save()
        messages.success(request,'Data Created Successfully')
        return redirect('add_product')

def display_products(request):
    displayed=ProductDB.objects.all()
    return render(request,"display_product.html",{'displayed':displayed})

def edit_products(request,edits_id):
    edits=ProductDB.objects.get(id=edits_id)
    categories = CategoryDB.objects.all()
    messages.success(request, "Updated Successfully")
    return render(request,"edit_product.html",{'edits':edits , 'categories':categories})

def update_products(request,updated_id):
    if request.method == "POST":
        cname = request.POST.get("cname01")
        pname = request.POST.get("product_name01")
        prices = request.POST.get("price01")
        s_desc = request.POST.get("description01")
        d_desc = request.POST.get("description001")
        brands = request.POST.get("brandname01")
        try:
            img=request.FILES["productimage1"]
            fs=FileSystemStorage()
            file1=fs.save(img.name ,img)
        except MultiValueDictKeyError:
            file1=ProductDB.objects.get(id=updated_id).image1
        ProductDB.objects.filter(id=updated_id).update(category_name=cname,product_name=pname,price=prices,short_desc=s_desc,detail_desc=d_desc,
                        brand=brands,image1=file1)

        try:
            img = request.FILES["productimage2"]
            fs = FileSystemStorage()
            file2 = fs.save(img.name, img)
        except MultiValueDictKeyError:
            file2 = ProductDB.objects.get(id=updated_id).image2
        ProductDB.objects.filter(id=updated_id).update(category_name=cname, product_name=pname, price=prices,
                                                              short_desc=s_desc, detail_desc=d_desc,
                                                              brand=brands, image2=file2)
        try:
            img = request.FILES["productimage3"]
            fs = FileSystemStorage()
            file3 = fs.save(img.name, img)
        except MultiValueDictKeyError:
            file3 = ProductDB.objects.get(id=updated_id).image3
        ProductDB.objects.filter(id=updated_id).update(category_name=cname, product_name=pname, price=prices,
                                                              short_desc=s_desc, detail_desc=d_desc,
                                                              brand=brands,image3=file3)
        messages.success(request,"Updated Successfully")
        return redirect('display_products')

def delete_products(request,deletedd_id):
    dellts=ProductDB.objects.filter(id=deletedd_id)
    dellts.delete()
    messages.success(request,"deleted successfully")
    return redirect('display_products')


# -----------LOGINPAGE--------------

def admin_login_page(request):
    return render(request,"admin_loginpage.html")

def admin_login(request):
    if request.method=="POST":
        uname=request.POST.get("username")
        pswrd=request.POST.get("password")
        if User.objects.filter(username__contains=uname).exists():
            data=authenticate(username=uname,password=pswrd)
            if data is not None:
                login(request,data)
                request.session['username']=uname
                request.session['password'] = pswrd
                messages.success(request, "Welcome to Admin Page")
                return redirect(index_page)
            else:
                messages.error(request,"Invalid password")
                return redirect(admin_login_page)
        else:
            return redirect(admin_login_page)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    messages.success(request,"logout success")
    return redirect('admin_login_page')


def display_contact(request):
    display=contactDb.objects.all()
    return render(request,"contact_display.html",{'display':display})

def Add_service(request):
    return render(request,"Add_services.html")

def save_service(request):
    if request.method=="POST":
        tt=request.POST.get("title")
        descc=request.POST.get("description")
        icon=request.POST.get("icons")
        obj=Service(title=tt,description=descc,icons=icon)
        obj.save()
        return redirect(Add_service)

def order_details(request):
    data=Checkout_submitDb.objects.all()
    return render(request,'order_details.html',{'data':data})

def cart_details(request):
    cart_data=CartDb.objects.all()
    return render(request,"cart_details.html",{'cart_data':cart_data})


