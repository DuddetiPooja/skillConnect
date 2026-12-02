from django.db import models
class Recommendation(models.Model):
    user = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE, related_name='recommendations')
    recommended_user = models.ForeignKey('accounts.CustomUser', on_delete = models.CASCADE,related_name='recommended_by')
    reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"recommendation form {self.user.username} to {self.recommended_user.username}"
