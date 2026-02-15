from django.shortcuts import render
from django.contrib.auth import login, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView
from .forms import SignUpForm, LoginForm, ProfileForm
from .models import CustomUser, Profile
from django.contrib.auth.hashers import check_password
import json

def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = SignUpForm()
    return render(request, 'udemy1/register.html', {'form': form})




def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            user = CustomUser.objects.filter(username=username).first()
            if user is None:
                similar_users = CustomUser.objects.filter(username__icontains=username[:5])
                similar_usernames = [u.username for u in similar_users]
                return JsonResponse({'success': False, 'error': 'Пользователь не найден', 'suggestions': similar_usernames}, status=400)
            
            if check_password(password, user.password):
                login(request, user)
                request.session['user_title'] = user.title
                return JsonResponse({'success': True, 'message': f'Вы вошли как {user.title}', 'redirect_url': '/'})
            else:
                return JsonResponse({'success': False, 'error': 'Неверный пароль'}, status=400)
        else:
            return JsonResponse({'success': False, 'error': 'Неверный ввод данных'}, status=400)
    
    else:
        form = LoginForm()
    return render(request, 'udemy1/login.html', {'form': form})



class HomeView(TemplateView):
    template_name = 'udemy1/home.html'


@csrf_exempt
def profile_view(request):
    profile = Profile.objects.get(user=request.user)

    if request.headers.get('Content-Type') == 'application/json':
        if request.method == 'GET':
            return JsonResponse({
                'username': request.user.username,
                'email': profile.email,
                'first_name': profile.first_name,
                'last_name': profile.last_name,
                'bio': profile.bio,
            })
        elif request.method == 'POST':
            try:
                data = json.loads(request.body)
                profile.first_name = data.get('first_name', profile.first_name)
                profile.last_name = data.get('last_name', profile.last_name)
                profile.bio = data.get('bio', profile.bio)
                profile.save()
                return JsonResponse({'status': 'success', 'message': 'Profile updated successfully!'})
            except Exception as e:
                return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'udemy1/profile.html', {'form': form, 'profile': profile})


def update_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        if any(field in request.POST for field in ['headline', 'description', 'email', 'first_name', 'last_name']):
            profile.headline = request.POST.get('headline', profile.headline)
            profile.description = request.POST.get('description', profile.description)
            profile.user.email = request.POST.get('email', profile.user.email)
            profile.user.first_name = request.POST.get('first_name', profile.user.first_name)
            profile.user.last_name = request.POST.get('last_name', profile.user.last_name)
            profile.user.save()
            profile.save()
        return redirect('home')
    return render(request, 'udemy1/update_profile.html', {'profile': profile})


@login_required
def change_name(request):
    if request.method == 'POST':
        new_name = request.POST.get('new_name')
        if new_name:
            request.user.last_name = new_name
            request.user.save()
        return redirect('update_profile')
    return render(request, 'udemy1/change_name.html')


@login_required
def change_password(request):
    if request.method == 'POST':
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if new_password == confirm_password:
            request.user.set_password(new_password)
            request.user.save()
            update_session_auth_hash(request, request.user)
            messages.success(request, "Your password has been changed successfully.", redirect)
            return redirect('update_profile')
            
        
        else:
            messages.error(request, "Passwords do not match. Please try again.")
    return render(request, 'udemy1/change_password.html')


@login_required
def change_email(request):
    if request.method == 'POST':
        new_email = request.POST.get('new_email')
        if new_email and new_email != request.user.email:
            request.user.email = new_email
            request.user.save()
            messages.success(request, 'Your email has been updated!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid email or email is the same as the current one.')
    return render(request, 'udemy1/change_email.html')


@login_required
def change_headline(request):
    if request.method == "POST":
        profile = request.user.profile
        profile.headline = request.POST.get('headline')
        profile.save()
        return redirect('update_profile.html')
    return render(request, 'change_headline.html')

