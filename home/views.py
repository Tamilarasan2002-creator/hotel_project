from decimal import Decimal
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Product, Coupon


def home(request):
    products = Product.objects.all()
    discount = request.session.get("discount", 0)
    coupon_code = request.session.get("coupon_code")

    for product in products:
        if discount:
            product.final_price = product.price * (1 - Decimal(discount) / 100)
        else:
            product.final_price = product.price

    return render(request, "home/home.html", {
        "products": products,
        "discount": discount,
        "coupon_code": coupon_code
    })


def apply_coupon(request):
    if request.method == "POST":
        coupon_code = request.POST.get("coupon", "").strip()

        try:
            coupon = Coupon.objects.get(code__iexact=coupon_code, active=True)
            request.session["discount"] = coupon.discount_percent
            request.session["coupon_code"] = coupon.code
            messages.success(
                request,
                f"🎉 Coupon applied! {coupon.discount_percent}% OFF on all items."
            )
        except Coupon.DoesNotExist:
            request.session["discount"] = 0
            if "coupon_code" in request.session:
                del request.session["coupon_code"]
            messages.error(request, "❌ Invalid or expired coupon code")

    return redirect("home")



def remove_coupon(request):
    if "discount" in request.session:
        del request.session["discount"]
    if "coupon_code" in request.session:
        del request.session["coupon_code"]
    
    messages.info(request, "Coupon removed")
    return redirect("home")


def category_page(request, category):
    # Redirect 'briyani' to the dedicated app view
    if category == 'briyani':
        return redirect('briyani')
    
    # For other categories, filter products
    products = Product.objects.filter(category=category)
    return render(request, "home/category.html", {
        "products": products,
        "category": category
    })


