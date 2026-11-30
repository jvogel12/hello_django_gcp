from django.test import SimpleTestCase
from django.urls import reverse
# Create your tests here.
class TestHomePage(SimpleTestCase):

    def test_hello_page_message(self):
        response = self.client.get(reverse('hello'))
        self.assertContains(response, 'Hello')

    def test_mentions_github_actions(self):
        response = self.client.get(reverse('hello'))
        self.assertContains(response, 'github')