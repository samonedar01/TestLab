from django.contrib import admin
from .models import Category, Test, Question, AnswerOption, Attempt, AttemptAnswer

class AnswerOptionInline(admin.TabularInline):
    model = AnswerOption
    extra = 4

class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1

@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_published', 'duration_minutes', 'created_at')
    list_filter = ('is_published', 'category')
    search_fields = ('title', 'description')
    inlines = [QuestionInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'order')
    list_filter = ('test',)
    inlines = [AnswerOptionInline]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)

class AttemptAnswerInline(admin.TabularInline):
    model = AttemptAnswer
    extra = 0
    readonly_fields = ('question', 'selected_option', 'is_correct')

@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ('test', 'participant_name', 'score', 'total_questions', 'started_at', 'finished_at')
    readonly_fields = ('started_at', 'finished_at', 'score', 'total_questions')
    inlines = [AttemptAnswerInline]
