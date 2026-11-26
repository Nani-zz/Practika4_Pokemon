from django.test import TestCase


class DogPageTests(TestCase):
    def test_home_page_loads_when_api_is_unavailable(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Породы собак")
