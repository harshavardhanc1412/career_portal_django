from django.shortcuts import render, get_object_or_404, redirect
from .models import Job
from .forms import ApplicationForm


def career_page(request):
    jobs = Job.objects.filter(status='open').order_by('-created_at')
    return render(request, 'jobs/career_page.html', {'jobs': jobs})


def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id, status='open')

    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.save()
            return redirect('success')
    else:
        form = ApplicationForm()

    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'form': form
    })


def success(request):
    return render(request, 'jobs/success.html')
