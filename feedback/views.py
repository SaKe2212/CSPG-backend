from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Feedback
from .forms import FeedbackForm
from .serializers import FeedbackSerializer

# ---------------- Web Views ----------------
@login_required
def feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    return render(request, 'feedback/feedback_list.html', {'feedbacks': feedbacks})

@login_required
def create_feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            fb = form.save(commit=False)
            fb.user = request.user
            fb.save()
            return redirect('feedback_list')
    else:
        form = FeedbackForm()
    return render(request, 'feedback/create_feedback.html', {'form': form})

@login_required
def update_feedback(request, feedback_id):
    fb = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    if request.method == 'POST':
        form = FeedbackForm(request.POST, instance=fb)
        if form.is_valid():
            form.save()
            return redirect('feedback_list')
    else:
        form = FeedbackForm(instance=fb)
    return render(request, 'feedback/update_feedback.html', {'form': form, 'feedback': fb})

@login_required
def delete_feedback(request, feedback_id):
    fb = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    fb.delete()
    return redirect('feedback_list')


# ---------------- API Views ----------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def feedback_list_api(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')
    serializer = FeedbackSerializer(feedbacks, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_feedback_api(request):
    serializer = FeedbackSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def update_feedback_api(request, feedback_id):
    fb = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    serializer = FeedbackSerializer(fb, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_feedback_api(request, feedback_id):
    fb = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    fb.delete()
    return Response({'message': 'Feedback deleted successfully'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def like_feedback_api(request, feedback_id):
    fb = get_object_or_404(Feedback, id=feedback_id)
    fb.likes.add(request.user)
    fb.dislikes.remove(request.user)
    return Response({'likes': fb.likes.count(), 'dislikes': fb.dislikes.count()})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def dislike_feedback_api(request, feedback_id):
    fb = get_object_or_404(Feedback, id=feedback_id)
    fb.dislikes.add(request.user)
    fb.likes.remove(request.user)
    return Response({'likes': fb.likes.count(), 'dislikes': fb.dislikes.count()})