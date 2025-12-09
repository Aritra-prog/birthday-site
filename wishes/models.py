from django.db import models

# Create your models here.
class BirthdayMessage(models.Model):
    receiver_name = models.CharField(max_length=100, default="My Best Friend")
    title = models.CharField(max_length=200)
    message = models.TextField()
    from_name = models.CharField(max_length=100, default="Your Best Friend")
    created_at = models.DateTimeField(auto_now_add=True)

    # NEW FIELDS
    show_on_home = models.BooleanField(default=False)
    show_in_list = models.BooleanField(default=True)
    is_special = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        # Enforce strict separation: special messages don't appear on home, home messages are not special
        if self.is_special and self.show_on_home:
            # If both are somehow set, prioritize special (don't show on home)
            self.show_on_home = False
        elif self.is_special:
            # Special messages never appear on home
            self.show_on_home = False
        elif self.show_on_home:
            # Home messages are not special
            self.is_special = False
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} - from {self.from_name}"
