from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    # Wait time between requests (simulating real user reading time).
    # Set this to 'between(0.1, 0.5)' if you want to simulate aggressive clicking.
    wait_time = between(1, 2.5)

    @task(3)
    def view_homepage(self):
        """Visits the homepage."""
        # verify=False ignores SSL errors if you are testing internal HTTPS
        with self.client.get("/", catch_response=True, verify=False) as response:
            if response.status_code != 200:
                response.failure(f"Got status {response.status_code}")

    @task(1)
    def view_other_page(self):
        """Visits another page less frequently."""
        # Change this path to a real page on your server
        self.client.get("/about", verify=False)
