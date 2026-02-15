from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Feedback
from .forms import FeedbackForm
from .serializers import FeedbackSerializer




@login_required
def feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-created_at')  
    return render(request, 'template/feedback/feedback_list.html', {'feedbacks': feedbacks})


@login_required
def create_feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            return redirect('feedback_list')
    else:
        form = FeedbackForm()
    return render(request, 'template/feedback/create_feedback.html', {'form': form})


@login_required
def delete_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    feedback.delete()
    return redirect('feedback_list')


@login_required
def update_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    if request.method == 'POST':
        feedback.content = request.POST.get('content')
        feedback.rating = int(request.POST.get('rating', feedback.rating))
        feedback.save()
        return redirect('feedback_list')
    return render(request, 'template/feedback/update_feedback.html', {'feedback': feedback})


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
    feedback = Feedback.objects.filter(id=feedback_id, user=request.user).first()
    if not feedback:
        return Response({'error': 'Feedback not found or not authorized'}, status=status.HTTP_404_NOT_FOUND)
    serializer = FeedbackSerializer(feedback, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_feedback_api(request, feedback_id):
    feedback = Feedback.objects.filter(id=feedback_id, user=request.user).first()
    if not feedback:
        return Response({'error': 'Feedback not found or not authorized'}, status=status.HTTP_404_NOT_FOUND)
    feedback.delete()
    return Response({'message': 'Feedback deleted successfully'}, status=status.HTTP_204_NO_CONTENT)


