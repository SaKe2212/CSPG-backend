from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .forms import SignUpForm, LoginForm, ProfileForm
from .models import CustomUser, Profile
from django.contrib.auth.hashers import check_password
from rest_framework.permissions import IsAuthenticated
import json


def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            if request.headers.get('Accept') == 'application/json':
                return JsonResponse({'success': True, 'message': 'Пользователь зарегистрирован', 'username': user.username})
            return redirect('home')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки ниже.')
            if request.headers.get('Accept') == 'application/json':
                return JsonResponse({'success': False, 'errors': form.errors}, status=400)
    else:
        form = SignUpForm()
    return render(request, 'register/register.html', {'form': form})

class RegisterAPI(APIView):
    def post(self, request):
        form = SignUpForm(request.data)
        if form.is_valid():
            user = form.save()
            return Response({'success': True, 'message': 'Пользователь зарегистрирован', 'username': user.username}, status=status.HTTP_201_CREATED)
        return Response({'success': False, 'errors': form.errors}, status=status.HTTP_400_BAD_REQUEST)

def login_view(request):
    wants_json = 'application/json' in request.headers.get('Accept', '')
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = CustomUser.objects.filter(username=username).first()
            if not user:
                similar_users = CustomUser.objects.filter(username__icontains=username[:5])
                similar_usernames = [u.username for u in similar_users]
                if wants_json:
                    return JsonResponse({'success': False, 'error': 'Пользователь не найден', 'suggestions': similar_usernames}, status=400)
                messages.error(request, 'Пользователь не найден.')
            elif check_password(password, user.password):
                login(request, user)
                request.session['user_title'] = user.title
                if wants_json:
                    return JsonResponse({'success': True, 'message': f'Вы вошли как {user.title}', 'redirect_url': '/'})
                return redirect('home')
            else:
                if wants_json:
                    return JsonResponse({'success': False, 'error': 'Неверный пароль'}, status=400)
                messages.error(request, 'Неверный пароль.')
        else:
            if wants_json:
                return JsonResponse({'success': False, 'error': 'Неверный ввод данных'}, status=400)
            messages.error(request, 'Неверный ввод данных.')
    else:
        form = LoginForm()
    return render(request, 'register/login.html', {'form': form})

class LoginAPI(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = CustomUser.objects.filter(username=username).first()
        if not user:
            return Response({'success': False, 'error': 'Пользователь не найден'}, status=status.HTTP_400_BAD_REQUEST)
        if check_password(password, user.password):
            login(request, user)
            return Response({'success': True, 'message': f'Вы вошли как {user.title}'})
        return Response({'success': False, 'error': 'Неверный пароль'}, status=status.HTTP_400_BAD_REQUEST)



@csrf_exempt
def profile_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.headers.get('Content-Type') == 'application/json':
        if request.method == 'GET':
            return JsonResponse({
                'username': request.user.username,
                'email': request.user.email,
                'first_name': profile.fullname or request.user.first_name,
                'last_name': request.user.last_name,
                'bio': profile.bio,
            })
        elif request.method == 'POST':
            try:
                data = json.loads(request.body)
                profile.fullname = data.get('first_name', profile.fullname)
                profile.bio = data.get('bio', profile.bio)
                profile.save()
                return JsonResponse({'status': 'success', 'message': 'Профиль успешно обновлен!'})
            except Exception as e:
                return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'profile.html', {'form': form, 'profile': profile})

class ProfileAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        return Response({
            'username': request.user.username,
            'email': request.user.email,
            'first_name': profile.fullname or request.user.first_name,
            'last_name': request.user.last_name,
            'bio': profile.bio
        })

    def post(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        profile.fullname = request.data.get('first_name', profile.fullname)
        profile.bio = request.data.get('bio', profile.bio)
        profile.save()
        return Response({'status': 'success', 'message': 'Профиль успешно обновлен!'})


@login_required
def update_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        profile.headline = request.POST.get('headline', profile.headline)
        profile.description = request.POST.get('description', profile.description)
        request.user.email = request.POST.get('email', request.user.email)
        request.user.first_name = request.POST.get('first_name', request.user.first_name)
        request.user.last_name = request.POST.get('last_name', request.user.last_name)
        request.user.save()
        profile.save()
        return redirect('home')
    return render(request, 'update_profile.html', {'profile': profile})

class UpdateProfileAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        profile.headline = request.data.get('headline', profile.headline)
        profile.description = request.data.get('description', profile.description)
        request.user.email = request.data.get('email', request.user.email)
        request.user.first_name = request.data.get('first_name', request.user.first_name)
        request.user.last_name = request.data.get('last_name', request.user.last_name)
        request.user.save()
        profile.save()
        return Response({'status': 'success', 'message': 'Профиль обновлен'})


@login_required
def change_name(request):
    if request.method == 'POST':
        new_name = request.POST.get('new_name')
        if new_name:
            request.user.last_name = new_name
            request.user.save()
        return redirect('update_profile')
    return render(request, 'change_name.html')

class ChangeNameAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        new_name = request.data.get('new_name')
        if new_name:
            request.user.last_name = new_name
            request.user.save()
            return Response({'status': 'success', 'message': 'Имя изменено'})
        return Response({'status': 'error', 'message': 'Имя не указано'}, status=status.HTTP_400_BAD_REQUEST)


@login_required
def change_password(request):
    if request.method == 'POST':
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if new_password == confirm_password:
            request.user.set_password(new_password)
            request.user.save()
            update_session_auth_hash(request, request.user)
            messages.success(request, "Пароль успешно изменен.")
            return redirect('update_profile')
        else:
            messages.error(request, "Пароли не совпадают.")
    return render(request, 'change_password.html')

class ChangePasswordAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        new_password = request.data.get('new_password')
        confirm_password = request.data.get('confirm_password')
        if new_password != confirm_password:
            return Response({'status': 'error', 'message': 'Пароли не совпадают'}, status=status.HTTP_400_BAD_REQUEST)
        request.user.set_password(new_password)
        request.user.save()
        update_session_auth_hash(request, request.user)
        return Response({'status': 'success', 'message': 'Пароль изменен'})


@login_required
def change_email(request):
    if request.method == 'POST':
        new_email = request.POST.get('new_email')
        if new_email and new_email != request.user.email:
            request.user.email = new_email
            request.user.save()
            messages.success(request, 'Email обновлен!')
            return redirect('home')
        else:
            messages.error(request, 'Неверный email или совпадает с текущим.')
    return render(request, 'change_email.html')

class ChangeEmailAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        new_email = request.data.get('new_email')
        if not new_email or new_email == request.user.email:
            return Response({'status': 'error', 'message': 'Неверный email или совпадает с текущим'}, status=status.HTTP_400_BAD_REQUEST)
        request.user.email = new_email
        request.user.save()
        return Response({'status': 'success', 'message': 'Email обновлен'})



@login_required
def change_headline(request):
    if request.method == "POST":
        profile = request.user.profile
        profile.headline = request.POST.get('headline')
        profile.save()
        return redirect('update_profile')
    return render(request, 'change_headline.html')

class ChangeHeadlineAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        profile = request.user.profile
        profile.headline = request.data.get('headline', profile.headline)
        profile.save()
        return Response({'status': 'success', 'message': 'Headline обновлен'})



def logout_view(request):
    logout(request)
    return redirect('home')

class LogoutAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        logout(request)
        return Response({'message': 'Вы вышли'}, status=status.HTTP_200_OK)
