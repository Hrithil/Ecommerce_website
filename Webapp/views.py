from urllib.parse import uses_relative

from django.shortcuts import render, redirect
from AdminApp.models import CategoryDB, ProductDB, Service
from AdminApp.views import index_page
from Webapp.models import *
from django.contrib import messages
import razorpay
# Create your views here.

def home_page(request):
    services=Service.objects.all()
    productss=ProductDB.objects.all()
    Categories=CategoryDB.objects.all()
    return render(request,"home.html",{'Categories':Categories,'productss':productss,'services':services})

def about_page(request):
    Categories = CategoryDB.objects.all()
    return render(request,"about.html",{'Categories':Categories})

def checkout_page(request):
    Categories = CategoryDB.objects.all()
    productss = CartDb.objects.filter(cart_uname=request.session['username'])
    sub_total = 0
    shipping_charge = 0
    total_amount = 0
    for i in productss:

        sub_total += int(i.cart_total)

        if sub_total > 100000:
            shipping_charge = 0
        elif sub_total > 50000:
            shipping_charge = 100
        else:
            shipping_charge = 250
        total_amount = sub_total + shipping_charge

    return render(request,"checkout.html",{'Categories':Categories,'productss':productss,  'sub_total':sub_total,
        'shipping_charge':shipping_charge,
        'total_amount':total_amount})

def save_checkout(request):
    if request.method=="POST":
        f=request.POST.get("fnames")
        em=request.POST.get("emails")
        mo=request.POST.get("mobiles")
        pl=request.POST.get("places")
        add=request.POST.get("addresss")
        pin=request.POST.get("posts")
        mess=request.POST.get("messages")
        tot=request.POST.get("totamt")
        us=request.POST.get("usnames")
        data=CartDb.objects.filter(cart_uname=request.session['username'])
        obj2=Checkout_submitDb(Fullname=f,email=em,mobile=mo,place=pl,address=add,pincode=pin,
                               tot_amount=tot,user_name=us,messages=mess)
        obj2.save()
        data.delete()
        return redirect(payment_page)


def contact_page(request):
    Categories = CategoryDB.objects.all()
    return render(request,"contact.html",{'Categories':Categories})

def bestseller_page(request):
    return render(request,"bestseller.html")

def shop_page(request):
    services = Service.objects.all()
    Categories = CategoryDB.objects.all()
    productss=ProductDB.objects.all()
    latest_products=ProductDB.objects.order_by('-id')[:3]
    return render(request,"shop.html",{'productss':productss,'Categories':Categories,'latest_products':latest_products,
                                       'services':services})

def filtered_page(request,cat_name):
    categoriess=CategoryDB.objects.all()
    productss=ProductDB.objects.all()
    singles=ProductDB.objects.filter(category_name=cat_name)
    return render(request,"filtered_products.html",{'singles':singles,'categoriess':categoriess,'productss':productss})

def single_products(request,pro_id):
    Categories = CategoryDB.objects.all()
    prodts=ProductDB.objects.get(id=pro_id)
    return render(request,"single_products.html",{'prodts':prodts,'Categories':Categories})

def signin_signup(request):
    return render(request,"signin_sigup.html")

def save_registration(request):
    if request.method=="POST":
        uname=request.POST.get("username01")
        p1=request.POST.get("password01")
        p2=request.POST.get("confirmpassword01")
        emails=request.POST.get("email01")
        obj=registerDb(username=uname,password=p1,confirm_pass=p2,email=emails)
        if registerDb.objects.filter(username=uname).exists():
            return redirect(signin_signup)
        elif registerDb.objects.filter(email=emails).exists():
            return redirect(signin_signup)
        else:
            obj.save()
            return redirect('signin_signup')

def userlogin(request):
        if request.method=="POST":
            uname1=request.POST.get("Username02")
            pass1=request.POST.get("Password02")
            if registerDb.objects.filter(username=uname1,password=pass1).exists():
                request.session["username"]=uname1
                request.session["password"]=pass1
                messages.success(request, "Welcome to User Page")
                return redirect(home_page)
            else:
                messages.error(request,"Invalid password")
                return redirect(signin_signup)
        else:
            return redirect(signin_signup)

def userlogout(request):
    del request.session['username']
    del request.session['password']
    messages.success(request,"logout success")
    return redirect('home_page')

def save_to_cart(request):
    if request.method=="POST":
        cqty=request.POST.get("quantity")
        cpr=request.POST.get("price")
        ctot=request.POST.get("total")
        cprod=request.POST.get("pname")
        cuname=request.POST.get("uname")
        obj3=CartDb(cart_guantity=cqty,cart_price=cpr,cart_total=ctot,
                   cart_prodname=cprod,cart_uname=cuname)
        obj3.save()
        messages.success(request, "Added to cart successfully")
        return redirect(home_page)

def delete_cart(request,delts_id):
    delets=CartDb.objects.filter(id=delts_id)
    delets.delete()
    messages.success(request,"Cart Removed 1 item ")
    return redirect('cart_page')

def cart_page(request):
    productss = CartDb.objects.filter(cart_uname=request.session['username'])

    sub_total=0
    shipping_charge=0
    total_amount=0
    for i in productss:

       sub_total += int(i.cart_total)

       if sub_total>100000:
            shipping_charge=0
       elif sub_total>50000:
            shipping_charge=100
       else:
            shipping_charge=250
       total_amount=sub_total+shipping_charge

    return render(request, "cart.html", {'productss': productss,
        'sub_total':sub_total,
        'shipping_charge':shipping_charge,
        'total_amount':total_amount})


def contact_register_save(request):
    if request.method=="POST":
        na=request.POST.get("names01")
        em=request.POST.get("emails01")
        ph=request.POST.get("phones01")
        pro=request.POST.get("projects01")
        sub=request.POST.get("subjects01")
        mes=request.POST.get("messages01")
        obj1=contactDb(c_names=na,c_emails=em,c_phones=ph,c_projects=pro,c_subjects=sub,c_messages=mes)
        obj1.save()
        return redirect(contact_page)


def help_now(request):
    return render(request,"Help.html")

def support_now(request):
    return render(request,"support.html")

def payment_page(request):
    customer = Checkout_submitDb.objects.order_by('-id').first()
    pay = float(customer.tot_amount)
    amount = int(pay * 100)
    pay_str = str(amount)

    if request.method=="POST":
        order_currency = "INR"
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT','VjHNO5zKeKxz8PYe7VnzwxMR'))

        payment = client.order.create({
        'amount': amount,
        'currency': order_currency,

    })

    return render(request, "payment.html", {
        'pay_str': pay_str,
        'amount':amount,
    })

