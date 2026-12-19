from django.shortcuts import get_object_or_404, render, redirect
from django.utils import timezone
from datetime import timedelta
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import Test, Attempt, AttemptAnswer, AnswerOption
import random

def test_list(request):
    tests = Test.objects.filter(is_published=True).select_related('category').prefetch_related('questions')
    return render(request, 'tests/test_list.html', {'tests': tests})


def test_detail(request, test_id):
    test = get_object_or_404(Test, pk=test_id, is_published=True)
    return render(request, 'tests/test_detail.html', {'test': test})


@require_POST
def start_attempt(request, test_id):
    test = get_object_or_404(Test, pk=test_id, is_published=True)
    if not test.questions.exists():
        messages.error(request, 'В этом тесте пока нет вопросов.')
        return redirect('test_detail', test_id=test.id)
    attempt = Attempt.objects.create(test=test, participant_name=request.POST.get('participant_name', '').strip()[:120], total_questions=test.questions.count())
    return redirect('take_test', attempt_id=attempt.id)


def take_test(request, attempt_id):
    attempt = get_object_or_404(Attempt.objects.select_related('test'), pk=attempt_id, finished_at__isnull=True)
    questions = attempt.test.questions.prefetch_related('options')
    deadline = attempt.started_at + timedelta(minutes=attempt.test.duration_minutes)
    remaining = max(0, int((deadline - timezone.now()).total_seconds()))
    return render(request, 'tests/take_test.html', {'attempt': attempt, 'questions': questions, 'remaining_seconds': remaining})


@require_POST
def submit_attempt(request, attempt_id):
    attempt = get_object_or_404(Attempt.objects.select_related('test'), pk=attempt_id)
    if attempt.finished_at:
        return redirect('result', attempt_id=attempt.id)
    questions = attempt.test.questions.all()
    score = 0
    for question in questions:
        option_id = request.POST.get(f'question_{question.id}')
        option = AnswerOption.objects.filter(pk=option_id, question=question).first() if option_id else None
        correct = bool(option and option.is_correct)
        score += int(correct)
        AttemptAnswer.objects.update_or_create(
            attempt=attempt, question=question,
            defaults={'selected_option': option, 'is_correct': correct},
        )
    attempt.score = score
    attempt.total_questions = questions.count()
    attempt.finished_at = timezone.now()
    attempt.save(update_fields=['score', 'total_questions', 'finished_at'])
    return redirect('result', attempt_id=attempt.id)


def result(request, attempt_id):
    attempt = get_object_or_404(Attempt.objects.select_related('test'), pk=attempt_id, finished_at__isnull=False)
    answers = attempt.answers.select_related('question', 'selected_option').prefetch_related('question__options')
    return render(request, 'tests/result.html', {'attempt': attempt, 'answers': answers})


def start_test(request, test_id):
    test = get_object_or_404(Test, id=test_id)

    questions = list(test.questions.all())

    selected_questions = random.sample(
        questions,
        min(30, len(questions))
    )

    attempt = Attempt.objects.create(
        test=test,
        participant_name="Участник",
        total_questions=len(selected_questions)
    )

    attempt.selected_questions.set(selected_questions)

    return redirect('take_test', attempt_id=attempt.id)
