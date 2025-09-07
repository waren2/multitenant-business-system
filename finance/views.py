from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from sales.models import Sale, Expense, Income
from logistics.models import Journey
from stock.models import Product, StockTransaction
from django.db.models import Sum, Avg

@login_required
def dashboard(request):
    business = request.user.business
    # totals per branch (simple)
    sales_total = Sale.objects.filter(business=business).aggregate(total=Sum('total'))['total'] or 0
    expenses_total = Expense.objects.filter(business=business).aggregate(total=Sum('amount'))['amount'] or 0
    incomes_total = Income.objects.filter(business=business).aggregate(total=Sum('amount'))['amount'] or 0
    journeys = Journey.objects.filter(business=business)
    freight_total = journeys.aggregate(total=Sum('freight_amount'))['total'] or 0
    fuel_total = journeys.aggregate(total=Sum('fuel_cost'))['fuel_cost'] or 0
    # avg selling price per product
    avg_prices = Product.objects.filter(business=business).values('name').annotate(avg_price=Avg('avg_selling_price'))
    profit = sales_total + incomes_total - expenses_total
    return render(request, "finance/dashboard.html", {"sales_total": sales_total, "expenses_total": expenses_total, "incomes_total": incomes_total, "profit": profit, "freight_total": freight_total, "fuel_total": fuel_total, "avg_prices": avg_prices})
