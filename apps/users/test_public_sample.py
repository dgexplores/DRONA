"""The public sample must remain isolated from staff identity and training records."""
from django.test import Client, SimpleTestCase

class PublicTrainingSampleTests(SimpleTestCase):
    def test_guest_can_open_sample_without_database(self):
        """A panel visitor can try a lesson without credentials or staff data."""
        response = self.client.get("/sample-training/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Protecting student records")
        self.assertContains(response, "No staff record or certificate is created")
        self.assertContains(self.client.get("/login/"), "/sample-training/")

    def test_valid_answers_are_graded_server_side(self):
        response = self.client.post("/sample-training/", {"q1":"b", "q2":"c", "q3":"a"})
        self.assertContains(response, "3 / 3")
        self.assertContains(response, "Sample passed")
        self.assertNotContains(response, "Download certificate")

    def test_incomplete_or_forged_submission_is_not_graded(self):
        for payload in ({"q1":"b"}, {"q1":"b","q2":"c","q3":"forged"}, {"q1":["b","a"],"q2":"c","q3":"a"}):
            response = self.client.post("/sample-training/", payload)
            self.assertContains(response, "Choose one answer for every question", status_code=400)
            self.assertNotContains(response, "Sample passed", status_code=400)

    def test_incorrect_answers_show_explanation(self):
        response = self.client.post("/sample-training/", {"q1":"a","q2":"a","q3":"b"})
        self.assertContains(response, "0 / 3")
        self.assertContains(response, "Review and retry")

    def test_csrf_is_required_for_post(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post("/sample-training/", {"q1":"b","q2":"c","q3":"a"}).status_code, 403)

    def test_private_dashboard_stays_protected(self):
        response = self.client.get("/analytics/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response["Location"])
