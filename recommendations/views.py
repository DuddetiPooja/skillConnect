from django.shortcuts import render
from django.shortcuts import render, redirect
from accounts.models import CustomUser
# Create your views here.
from .models import Recommendation
def recommendation_list(request):
    recommendations = Recommendation.objects.all()
    return render(request, 'recommendations/recommendation_list.html', {'recommendations': recommendations})
def recommendation_detail(request, pk):
    recommendation = Recommendation.objects.get(pk=pk)
    return render(request, 'recommendations/recommendation_detail.html', {'recommendation': recommendation})
def create_recommendation(request):
    if request.method == 'POST':
        user = request.user
        recommended_user_id = request.POST.get('recommended_user_id')
        reason = request.POST.get('reason', '')
        recommended_user = CustomUser.objects.get(id=recommended_user_id)
        recommendation = Recommendation.objects.create(user=user, recommended_user=recommended_user, reason=reason)
        return redirect('recommendation_detail', pk=recommendation.pk)
    else:
        users= CustomUser.objects.exclude(id=request.user.id)
        return render (request, 'recommendations/create_recommendation.html', {'users': users})
    
