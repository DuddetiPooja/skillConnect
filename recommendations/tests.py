from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Recommendation
# Create your tests here.

User = get_user_model()

class RecommendationModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', email='test@example.com', password='password')
        self.recommended_user = User.objects.create_user(username='recommendeduser', email='recommended@example.com', password='password')

    def test_recommendation_creation(self):
        recommendation = Recommendation.objects.create(
            user=self.user,
            recommended_user=self.recommended_user,
            reason="Test reason"
        )
        self.assertEqual(recommendation.user, self.user)
        self.assertEqual(recommendation.recommended_user, self.recommended_user)
        self.assertEqual(recommendation.reason, "Test reason")