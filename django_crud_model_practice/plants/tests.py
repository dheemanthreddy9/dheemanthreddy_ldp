from django.test import TestCase
from django.urls import reverse
from .models import Plant, Category
from .forms import PlantForm


# 1. Model Testing

class PlantModelTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name="Flowering Plants"
        )

        self.plant = Plant.objects.create(
            name="Rose",
            category=self.category,
            price=50.00,
            quantity=10,
            description="Red Rose Plant"
        )

    def test_plant_creation(self):
        self.assertEqual(self.plant.name, "Rose")
        self.assertEqual(self.plant.price, 50.00)
        self.assertEqual(self.plant.quantity, 10)

    def test_plant_exists(self):
        self.assertEqual(Plant.objects.count(), 1)

    def test_category_relationship(self):
        self.assertEqual(
            self.plant.category.name,
            "Flowering Plants"
        )

    def test_plant_string_representation(self):
        self.assertEqual(str(self.plant), "Rose")


# 2. Form Testing

class PlantFormTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name="Vegetable Plants"
        )

    def test_valid_plant_form(self):
        form_data = {
            'name': 'Tomato',
            'category': self.category.id,
            'price': 40.00,
            'quantity': 15,
            'description': 'Tomato Plant'
        }

        form = PlantForm(data=form_data)

        self.assertTrue(form.is_valid())

    def test_invalid_plant_form(self):
        form_data = {
            'name': '',
            'category': self.category.id,
            'price': 40.00,
            'quantity': 15,
            'description': 'Tomato Plant'
        }

        form = PlantForm(data=form_data)

        self.assertFalse(form.is_valid())


# 3. View Testing

class PlantViewTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name="Flowering Plants"
        )

        self.plant = Plant.objects.create(
            name="Rose",
            category=self.category,
            price=50.00,
            quantity=10,
            description="Red Rose Plant"
        )

    def test_plant_list_view(self):
        response = self.client.get(
            reverse('plant_list')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response, 'plants/plant_list.html'
        )
        self.assertContains(response, 'Rose')

    def test_plant_detail_view(self):
        response = self.client.get(
            reverse('plant_detail', args=[self.plant.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Rose')

    def test_add_plant_view(self):
        response = self.client.get(
            reverse('add_plant')
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response, 'plants/plant_form.html'
        )

    def test_update_plant_view(self):
        response = self.client.get(
            reverse('update_plant', args=[self.plant.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Rose')

    def test_plant_not_found(self):
        response = self.client.get(
            reverse('plant_detail', args=[999])
        )

        self.assertEqual(response.status_code, 404)


# 4. CRUD Testing

class PlantCRUDTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name="Fruit Plants"
        )

        self.plant = Plant.objects.create(
            name="Mango",
            category=self.category,
            price=100.00,
            quantity=5,
            description="Mango Plant"
        )

    def test_create_plant(self):
        response = self.client.post(
            reverse('add_plant'),
            {
                'name': 'Banana',
                'category': self.category.id,
                'price': 60.00,
                'quantity': 20,
                'description': 'Banana Plant'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Plant.objects.filter(name='Banana').exists()
        )

    def test_update_plant(self):
        response = self.client.post(
            reverse('update_plant', args=[self.plant.id]),
            {
                'name': 'Updated Mango',
                'category': self.category.id,
                'price': 150.00,
                'quantity': 10,
                'description': 'Updated Mango Plant'
            }
        )

        self.assertEqual(response.status_code, 302)

        self.plant.refresh_from_db()

        self.assertEqual(self.plant.name, 'Updated Mango')
        self.assertEqual(self.plant.price, 150.00)

    def test_delete_plant(self):
        response = self.client.post(
            reverse('delete_plant', args=[self.plant.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Plant.objects.filter(id=self.plant.id).exists()
        )

    def test_delete_requires_post(self):
        response = self.client.get(
            reverse('delete_plant', args=[self.plant.id])
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(
            Plant.objects.filter(id=self.plant.id).exists()
        )


# 5. URL Testing

class PlantURLTest(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name="Flowering Plants"
        )

        self.plant = Plant.objects.create(
            name="Sunflower",
            category=self.category,
            price=35.00,
            quantity=8
        )

    def test_plant_list_url(self):
        response = self.client.get('/plants/')
        self.assertEqual(response.status_code, 200)

    def test_plant_detail_url(self):
        response = self.client.get(
            f'/plants/{self.plant.id}/'
        )
        self.assertEqual(response.status_code, 200)

    def test_add_plant_url(self):
        response = self.client.get('/plants/add/')
        self.assertEqual(response.status_code, 200)