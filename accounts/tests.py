from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import Profile
from skills.models import Skill


class AccountFlowTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Share what you know")

    def test_registration_creates_user_and_profile(self):
        response = self.client.post(reverse("register"), {
            "username": "learner_one",
            "password": "StrongPass123!",
        })
        self.assertRedirects(response, reverse("login"))
        user = User.objects.get(username="learner_one")
        self.assertTrue(Profile.objects.filter(user=user).exists())

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('dashboard')}")

    def test_login_redirects_to_dashboard(self):
        User.objects.create_user(username="learner", password="StrongPass123!")
        response = self.client.post(reverse("login"), {
            "username": "learner",
            "password": "StrongPass123!",
        })
        self.assertRedirects(response, reverse("dashboard"))

    def test_profile_saves_teach_and_learn_skills(self):
        user = User.objects.create_user(username="teacher", password="StrongPass123!")
        profile = Profile.objects.create(user=user)
        python, _ = Skill.objects.get_or_create(name="Python")
        react, _ = Skill.objects.get_or_create(name="React")
        self.client.force_login(user)
        response = self.client.post(reverse("profile"), {
            "bio": "I enjoy building web apps.",
            "teach": [str(python.id)],
            "learn": [str(react.id)],
        })
        self.assertRedirects(response, reverse("profile"))
        profile.refresh_from_db()
        self.assertEqual(profile.bio, "I enjoy building web apps.")
        self.assertIn(python, profile.skills_teach.all())
        self.assertIn(react, profile.skills_learn.all())

    def test_dashboard_suggests_people_who_teach_requested_skills(self):
        learner = User.objects.create_user(username="learner", password="StrongPass123!")
        mentor = User.objects.create_user(username="mentor", password="StrongPass123!")
        python = Skill.objects.create(name="Python")
        learner_profile = Profile.objects.create(user=learner)
        mentor_profile = Profile.objects.create(user=mentor)
        learner_profile.skills_learn.add(python)
        mentor_profile.skills_teach.add(python)
        self.client.force_login(learner)
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "mentor")
