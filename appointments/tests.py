from django.test import TestCase, Client
from django.urls import reverse


class HomeViewTests(TestCase):
    def test_home_view_returns_200(self):
        client = Client()
        response = client.get(reverse('appointments:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Appointments Module")
