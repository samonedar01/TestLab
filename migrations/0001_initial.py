from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=120, unique=True, verbose_name='Название')), ('description', models.TextField(blank=True, verbose_name='Описание'))],
        ),
        migrations.CreateModel(
            name='Test',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('title', models.CharField(max_length=200, verbose_name='Название теста')), ('description', models.TextField(blank=True, verbose_name='Описание')), ('duration_minutes', models.PositiveIntegerField(default=30, verbose_name='Время на прохождение (минуты)')), ('is_published', models.BooleanField(default=True, verbose_name='Опубликован')), ('created_at', models.DateTimeField(auto_now_add=True)), ('category', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='tests', to='tests.category'))],
            options={'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='Question',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('text', models.TextField(verbose_name='Текст вопроса')), ('order', models.PositiveIntegerField(default=1, verbose_name='Порядок')), ('test', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='questions', to='tests.test'))],
            options={'ordering': ['order', 'id']},
        ),
        migrations.CreateModel(
            name='AnswerOption',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('text', models.CharField(max_length=500, verbose_name='Вариант ответа')), ('is_correct', models.BooleanField(default=False, verbose_name='Правильный ответ')), ('question', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='options', to='tests.question'))],
            options={'ordering': ['id']},
        ),
        migrations.CreateModel(
            name='Attempt',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('participant_name', models.CharField(blank=True, max_length=120, verbose_name='Имя участника')), ('started_at', models.DateTimeField(auto_now_add=True)), ('finished_at', models.DateTimeField(blank=True, null=True)), ('score', models.PositiveIntegerField(default=0)), ('total_questions', models.PositiveIntegerField(default=0)), ('test', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='attempts', to='tests.test'))],
            options={'ordering': ['-started_at']},
        ),
        migrations.CreateModel(
            name='AttemptAnswer',
            fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('is_correct', models.BooleanField(default=False)), ('attempt', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='answers', to='tests.attempt')), ('question', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to='tests.question')), ('selected_option', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to='tests.answeroption'))],
            options={'constraints': [models.UniqueConstraint(fields=('attempt', 'question'), name='unique_attempt_question')]},
        ),
    ]
