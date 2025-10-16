from django.shortcuts import render, redirect
from .models import Question, Choice, UserAnswer
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# Home view
def home(request):
    return render(request, 'quiz/home.html')

# Quiz view
@login_required
def quiz_view(request):
    questions = Question.objects.all()
    if request.method == 'POST':
        # Clear previous answers
        UserAnswer.objects.filter(user=request.user).delete()
        for question in questions:
            selected_choice_id = request.POST.get(f'question_{question.id}')
            if selected_choice_id:
                choice = Choice.objects.get(id=selected_choice_id)
                UserAnswer.objects.create(
                    user=request.user, question=question, selected_choice=choice
                )
        return redirect('result')
    return render(request, 'quiz/quiz.html', {'questions': questions})

# Result view
@login_required
def result_view(request):
    user_answers = UserAnswer.objects.filter(user=request.user)
    score = sum(1 for ans in user_answers if ans.selected_choice.is_correct)
    total = user_answers.count()
    return render(request, 'quiz/result.html', {'score': score, 'total': total})

# Signup view
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('quiz')
    else:
        form = UserCreationForm()
    return render(request, 'quiz/signup.html', {'form': form})