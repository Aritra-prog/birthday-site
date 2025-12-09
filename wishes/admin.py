from django.contrib import admin
from django import forms
from .models import BirthdayMessage

class BirthdayMessageForm(forms.ModelForm):
    class Meta:
        model = BirthdayMessage
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()
        is_special = cleaned_data.get('is_special')
        show_on_home = cleaned_data.get('show_on_home')

        if is_special and show_on_home:
            raise forms.ValidationError("Special messages cannot be shown on home page.")
        return cleaned_data

@admin.register(BirthdayMessage)
class BirthdayMessageAdmin(admin.ModelAdmin):
    form = BirthdayMessageForm
    list_display = (
        'title',
        'from_name',
        'receiver_name',
        'show_on_home',
        'show_in_list',
        'is_special',
        'created_at',
    )
    list_filter = ('show_on_home', 'show_in_list', 'is_special', 'created_at')
    search_fields = ('title', 'message', 'from_name', 'receiver_name')
