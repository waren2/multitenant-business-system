from django.shortcuts import render

# Create your views here.






from django.shortcuts import render, redirect
from .models import Sale, SaleItem, Expense, Income
from stock.models import Product, StockTransaction
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO
from django.db.models import Sum

@login_required
def sales_view(request):
    business = request.user.business
    if request.method == "POST":
        # handle sale creation
        total = float(request.POST.get("total") or 0)
        sale = Sale.objects.create(business=business, total=total)
        pids = request.POST.getlist("product_id[]")
        qts = request.POST.getlist("quantity[]")
        pr = request.POST.getlist("price[]")
        for pid, q, price in zip(pids, qts, pr):
            prod = Product.objects.get(id=int(pid))
            SaleItem.objects.create(sale=sale, product=prod, quantity=int(q), price=float(price))
            # record stock out
            StockTransaction.objects.create(product=prod, business=business, quantity=int(q), tx_type='sale')
        messages.success(request, "Sale recorded")
        return redirect("sales:sales")
    sales = Sale.objects.filter(business=business).order_by("-date")
    products = Product.objects.filter(business=business)
    return render(request, "sales/sales.html", {"sales": sales, "products": products})

@login_required
def sales_daily_report(request, date=None):
    # if date param omitted, show today's
    business = request.user.business
    import datetime
    if not date:
        date = datetime.date.today()
    expenses = Expense.objects.filter(business=business, date=date).aggregate(total=Sum('amount'))['total'] or 0
    incomes = Income.objects.filter(business=business, date=date).aggregate(total=Sum('amount'))['total'] or 0
    sales_total = Sale.objects.filter(business=business, date=date).aggregate(total=Sum('total'))['total'] or 0
    net = sales_total + incomes - expenses
    return render(request, "sales/daily_report.html", {"date": date, "expenses": expenses, "incomes": incomes, "sales_total": sales_total, "net": net})

@login_required
def sales_pdf(request):
    business = request.user.business
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(40, 800, f"{business.name} - Sales Report")
    y = 760
    sales = Sale.objects.filter(business=business).order_by('-date')[:50]
    for s in sales:
        p.setFont("Helvetica", 12)
        p.drawString(40, y, f"Date: {s.date} Total: {s.total}")
        y -= 18
        if y < 80:
            p.showPage()
            y = 800
    p.save()
    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')
