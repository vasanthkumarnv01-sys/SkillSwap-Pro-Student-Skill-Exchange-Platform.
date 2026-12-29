from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from swaps.models import SwapRequest


class SwapRequestFlowTests(TestCase):
    def setUp(self):
        self.sender = User.objects.create_user(username="sender", password="StrongPass123!")
        self.receiver = User.objects.create_user(username="receiver", password="StrongPass123!")

    def test_send_request(self):
        self.client.force_login(self.sender)
        response = self.client.post(reverse("send_request", args=[self.receiver.id]), {
            "offered": "Python",
            "requested": "React",
        })
        self.assertRedirects(response, reverse("browse"))
        self.assertTrue(SwapRequest.objects.filter(sender=self.sender, receiver=self.receiver).exists())

    def test_receiver_can_accept_request(self):
        swap = SwapRequest.objects.create(
            sender=self.sender,
            receiver=self.receiver,
            skill_offered="Python",
            skill_requested="React",
        )
        self.client.force_login(self.receiver)
        response = self.client.post(reverse("accept", args=[swap.id]))
        self.assertRedirects(response, reverse("requests"))
        swap.refresh_from_db()
        self.assertEqual(swap.status, "Accepted")

    def test_other_user_cannot_accept_request(self):
        swap = SwapRequest.objects.create(
            sender=self.sender,
            receiver=self.receiver,
            skill_offered="Python",
            skill_requested="React",
        )
        stranger = User.objects.create_user(username="stranger", password="StrongPass123!")
        self.client.force_login(stranger)
        response = self.client.post(reverse("accept", args=[swap.id]))
        self.assertEqual(response.status_code, 404)
