from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, redirect
from .models import Product, StockTransaction
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def product_list(request):
    business = request.user.business
    if request.method == "POST":
        name = request.POST.get("name")
        code = request.POST.get("code")
        opening = int(request.POST.get("opening") or 0)
        Product.objects.create(business=business, name=name, code=code, opening_stock=opening)
        messages.success(request, "Product created")
        return redirect("stock:products")
    products = Product.objects.filter(business=business)
    return render(request, "stock/products.html", {"products": products})

@login_required
def stock_transaction(request):
    if request.method == "POST":
        pid = int(request.POST.get("product"))
        tx_type = request.POST.get("tx_type")
        qty = int(request.POST.get("quantity") or 0)
        product = Product.objects.get(id=pid)
        StockTransaction.objects.create(product=product, business=request.user.business, branch=request.user.branch, quantity=qty, tx_type=tx_type)
        messages.success(request, "Stock transaction recorded")
    return redirect("stock:products")
