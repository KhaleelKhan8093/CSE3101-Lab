from django.test import TestCase
from django.urls import reverse
from .models import Todo


class TodoTests(TestCase):

    def setUp(self):
        self.task = Todo.objects.create(title='Test task')

    def test_list_page(self):
        response = self.client.get(reverse('tasks:list'))
        self.assertContains(response, 'Test task')

    def test_create_task(self):
        self.client.post(reverse('tasks:create'), {'title': 'New one'})
        self.assertEqual(Todo.objects.count(), 2)

    def test_blank_title_not_saved(self):
        self.client.post(reverse('tasks:create'), {'title': '   '})
        self.assertEqual(Todo.objects.count(), 1)

    def test_long_title_not_saved(self):
        self.client.post(reverse('tasks:create'), {'title': 'a' * 151})
        self.assertEqual(Todo.objects.count(), 1)

    def test_update_task(self):
        url = reverse('tasks:update', args=[self.task.pk])
        self.client.post(url, {'title': 'Changed'})
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, 'Changed')
        self.assertEqual(Todo.objects.count(), 1)

    def test_checkbox(self):
        self.client.post(reverse('tasks:toggle', args=[self.task.pk]))
        self.task.refresh_from_db()
        self.assertTrue(self.task.completed)

    def test_delete_only_on_post(self):
        url = reverse('tasks:delete', args=[self.task.pk])
        self.client.get(url)
        self.assertEqual(Todo.objects.count(), 1)
        self.client.post(url)
        self.assertEqual(Todo.objects.count(), 0)

    def test_missing_task(self):
        response = self.client.get(reverse('tasks:detail', args=[999]))
        self.assertEqual(response.status_code, 404)
