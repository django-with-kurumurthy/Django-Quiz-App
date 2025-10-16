from django.contrib import admin
from .models import Question, Choice, UserAnswer

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['question_text', 'created_at']

admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(UserAnswer)