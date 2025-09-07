from django.shortcuts import render

# Create your views here.







from django.shortcuts import render, redirect, get_object_or_404
from .models import Order, OrderItem
from stock.models import Product
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from stock.models import StockTransaction

@login_required
def order_list(request):
    business = request.user.business
    if request.method == "POST":
        branch_id = request.POST.get("branch")
        destination = request.POST.get("destination")
        delivery_fee = request.POST.get("delivery_fee") or 0
        order = Order.objects.create(business=business, destination=destination, delivery_fee=delivery_fee)
        # receive product lists in arrays product_id[], quantity[], price[]
        products = request.POST.getlist("product_id[]")
        quantities = request.POST.getlist("quantity[]")
        prices = request.POST.getlist("price[]")
        for p, q, pr in zip(products, quantities, prices):
            prod = Product.objects.get(id=int(p))
            OrderItem.objects.create(order=order, product=prod, quantity=int(q), purchase_price=float(pr))
        messages.success(request, "Order created")
        return redirect("orders:list")
    orders = Order.objects.filter(business=business)
    products = Product.objects.filter(business=business)
    return render(request, "orders/orders.html", {"orders": orders, "products": products})

@login_required
def receive_item(request, item_id):
    item = get_object_or_404(OrderItem, id=item_id)
    qty = int(request.POST.get("delivered") or 0)
    item.delivered += qty
    item.save()
    # create stock transaction
    StockTransaction.objects.create(product=item.product, business=item.order.business, branch=item.order.branch, quantity=qty, tx_type="in")
    item.order.update_status()
    messages.success(request, "Received recorded")
    return redirect("orders:list")
