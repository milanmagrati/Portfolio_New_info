import json
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from portfolio.models import ContactMessage, Profile, Project, Skill, TimelineItem


class PortfolioLandingTests(TestCase):
    def setUp(self):
        call_command('seed_portfolio')

    def test_seed_populates_core_identity(self):
        profile = Profile.objects.first()
        self.assertIsNotNone(profile)
        self.assertEqual(profile.full_name, 'Milan Magrati')
        self.assertEqual(profile.role_title, 'AI Engineer')
        self.assertIn('Bachelor of Engineering in Information Technology', profile.education)
        self.assertGreaterEqual(Project.objects.count(), 4)
        self.assertGreaterEqual(Skill.objects.count(), 12)
        self.assertGreaterEqual(TimelineItem.objects.count(), 3)

    def test_landing_page_renders_with_identity(self):
        response = self.client.get(reverse('portfolio:landing'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Milan Magrati')
        self.assertContains(response, 'AI Engineer')
        self.assertContains(response, 'Bachelor of Engineering in Information Technology')
        self.assertContains(response, 'AetherRAG')

    def test_contact_api_persists_valid_message(self):
        payload = {
            'name': 'Alex Rivera',
            'email': 'alex@example.com',
            'subject': 'AI Systems Collaboration',
            'message': 'Hi Milan, we would love to discuss an AI Engineer role with your background.',
        }
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            data=json.dumps(payload),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertTrue(data['ok'])
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.first().email, 'alex@example.com')

    def test_contact_api_rejects_invalid_message(self):
        payload = {
            'name': 'A',
            'email': 'not-an-email',
            'subject': '',
            'message': 'short',
        }
        response = self.client.post(
            reverse('portfolio:contact_submit'),
            data=json.dumps(payload),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertFalse(data['ok'])
        self.assertIn('email', data['errors'])
        self.assertEqual(ContactMessage.objects.count(), 0)
