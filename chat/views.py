from django.shortcuts import render

# Create your views here.


from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def chat_room(request):
    return render(request, "chat/room.html", {"business_id": request.user.business.id, "branch_id": request.user.branch.id if request.user.branch else "all"})
from django.http import HttpResponse

def index(request):
    return HttpResponse("Chat app is working!")









