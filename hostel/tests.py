from django.test import TestCase
from hostel.models import Hostel

class HostelModelTest(TestCase):
    def test_create_hostel(self):
        hostel = Hostel.objects.create(name="Hostel A", code="HA", hostel_type="MALE", address="Pune")
        self.assertEqual(hostel.name, "Hostel A")