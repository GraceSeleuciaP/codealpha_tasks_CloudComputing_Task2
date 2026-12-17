import tempfile
import unittest
from pathlib import Path
import app as project

class BusPassTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        project.DB_PATH = Path(self.temp.name) / "test.db"
        project.initialize_db()
        self.client = project.app.test_client()

    def tearDown(self):
        self.temp.cleanup()

    def test_application_creates_unique_pass_and_server_fare(self):
        response = self.client.post("/api/passes", json={
            "name": "Asha", "email": "asha@example.com",
            "route": "Central - Campus", "fare": 1
        })
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertEqual(data["fare"], 25)
        self.assertTrue(data["pass_id"].startswith("BUS-"))

    def test_invalid_route_rejected(self):
        response = self.client.post("/api/passes", json={
            "name": "Asha", "email": "asha@example.com", "route": "Unknown"
        })
        self.assertEqual(response.status_code, 400)

    def test_status_can_be_updated(self):
        created = self.client.post("/api/passes", json={
            "name": "Asha", "email": "asha@example.com", "route": "Central - Campus"
        }).get_json()
        response = self.client.patch(
            f"/api/passes/{created['pass_id']}/status", json={"status": "Approved"}
        )
        self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()
