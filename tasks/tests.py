from django.test import Client, TestCase
from django.urls import reverse

from .models import Todo


class TodoCrudTests(TestCase):
    def setUp(self):
        self.task = Todo.objects.create(title="First", description="Original")

    def url(self, name, pk=None):
        return reverse(f"tasks:{name}", args=[pk or self.task.pk])

    def test_empty_list_message(self):
        Todo.objects.all().delete()
        self.assertContains(self.client.get(reverse("tasks:list")), "No tasks yet")

    def test_list_and_detail(self):
        self.assertContains(self.client.get(reverse("tasks:list")), "First")
        self.assertContains(self.client.get(self.url("detail")), "Original")

    def test_create_without_description(self):
        self.assertEqual(self.client.get(reverse("tasks:create")).status_code, 200)
        response = self.client.post(reverse("tasks:create"), {"title": "Second"})
        new = Todo.objects.get(title="Second")
        self.assertRedirects(response, self.url("detail", new.pk))
        self.assertFalse(new.completed)

    def test_invalid_titles_rejected(self):
        for title in ["", "   ", "x" * 151]:
            response = self.client.post(reverse("tasks:create"), {"title": title, "description": "kept"})
            self.assertTrue(response.context["form"].errors["title"])
            self.assertContains(response, "kept")
        self.assertEqual(Todo.objects.count(), 1)

    def test_update_keeps_primary_key(self):
        self.assertContains(self.client.get(self.url("update")), "Original")
        for completed in (True, False):
            data = {"title": "Edited", "description": "Changed"}
            if completed:
                data["completed"] = "on"
            self.client.post(self.url("update"), data)
            self.task.refresh_from_db()
            self.assertEqual((self.task.title, self.task.completed), ("Edited", completed))
        self.assertEqual(Todo.objects.count(), 1)

    def test_delete_needs_post(self):
        other = Todo.objects.create(title="Keep me")
        url = self.url("delete")
        self.assertContains(self.client.get(url), "First")
        self.assertEqual(Todo.objects.count(), 2)
        self.assertRedirects(self.client.post(url), reverse("tasks:list"))
        self.assertEqual(list(Todo.objects.all()), [other])
        self.assertEqual(self.client.get(self.url("detail")).status_code, 404)

    def test_missing_task_is_404(self):
        for name in ("detail", "update", "delete"):
            self.assertEqual(self.client.get(self.url(name, 9999)).status_code, 404)

    def test_post_without_csrf_token_refused(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post(self.url("delete")).status_code, 403)
        self.assertEqual(Todo.objects.count(), 1)
