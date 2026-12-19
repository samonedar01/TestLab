from django.db import models

class Category(models.Model):
    name = models.CharField('Название', max_length=120, unique=True)
    description = models.TextField('Описание', blank=True)
    def __str__(self): return self.name

class Test(models.Model):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='tests')
    title = models.CharField('Название теста', max_length=200)
    description = models.TextField('Описание', blank=True)
    duration_minutes = models.PositiveIntegerField('Время на прохождение (минуты)', default=30)
    is_published = models.BooleanField('Опубликован', default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ['-created_at']
    def __str__(self): return self.title
    @property
    def question_count(self): return self.questions.count()

class Question(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField('Текст вопроса')
    order = models.PositiveIntegerField('Порядок', default=1)
    class Meta: ordering = ['order', 'id']
    def __str__(self): return f'{self.test.title} — вопрос {self.order}'

class AnswerOption(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    text = models.CharField('Вариант ответа', max_length=500)
    is_correct = models.BooleanField('Правильный ответ', default=False)
    class Meta: ordering = ['id']
    def __str__(self): return self.text[:80]

class Attempt(models.Model):
    test = models.ForeignKey(Test, on_delete=models.PROTECT, related_name='attempts')
    selected_questions = models.ManyToManyField(
        Question,
        related_name='attempts',
        blank=True
    )
    participant_name = models.CharField('Имя участника', max_length=120, blank=True)
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    score = models.PositiveIntegerField(default=0)
    total_questions = models.PositiveIntegerField(default=0)
    class Meta: ordering = ['-started_at']
    @property
    def percentage(self):
        return round(self.score / self.total_questions * 100) if self.total_questions else 0

class AttemptAnswer(models.Model):
    attempt = models.ForeignKey(Attempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(AnswerOption, on_delete=models.SET_NULL, null=True, blank=True)
    is_correct = models.BooleanField(default=False)
    class Meta: constraints = [models.UniqueConstraint(fields=['attempt', 'question'], name='unique_attempt_question')]
