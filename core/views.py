from django.shortcuts import render,redirect
from .forms import codeReviewForm
from .utils import optimize_code
from .models import *
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

def home(request):
    return render(request, "home.html")
@login_required
def optimization(request):
    # print(request.user.free_access_count)

    optimized = None
    if request.method == "POST":
        form = codeReviewForm(request.POST)
        if form.is_valid():
            # language = form.cleaned_data['language']
            # code = form.cleaned_data['code']
            question=form.cleaned_data['question']
            optimized = optimize_code(question)
            
            CodeReview.objects.create(
                user=request.user,
                question=question,
                optimized_code=optimized
)
            # return redirect('home')


            # if request.user.free_access_count > 0:
            #     optimized = optimize_code(code, language)
            #     request.user.free_access_count -= 1
            #     request.user.save()
            # else:
            #     optimized = "❌ You have used all your free access quota."

    else:
        form = codeReviewForm()

    return render(request, 'optimization.html', {'form': form, 'optimized': optimized})
@login_required
def history(request,):
    hist=CodeReview.objects.filter(user=request.user).order_by('-created_at')
    paginator=Paginator(hist,5)
    page_number=request.GET.get('page')
    hist = paginator.get_page(page_number)

    return render(request,"history.html",{'hist':hist})

@login_required
def delete_history(request,pk):
    delete_hist=CodeReview.objects.get(pk=pk,user=request.user)
    delete_hist.delete()
    return redirect('history')
    
