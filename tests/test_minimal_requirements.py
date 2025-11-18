import pytest
import json
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
class TestCareersAPI:
    @pytest.fixture
    def sample_post_data(self):
        return {
            "username": "testuser",
            "title": "Test Post Title",
            "content": "This is a test post content",
        }

    @pytest.fixture
    def sample_updated_data(self):
        return {
            "title": "Updated Post Title",
            "content": "This is updated post content",
        }

    @pytest.fixture
    def create_post(self, client, sample_post_data):
        response = client.post(
            reverse("career-list"),
            data=json.dumps(sample_post_data),
            content_type="application/json",
        )
        return response

    def test_create_post_success(self, client, sample_post_data):
        response = client.post(
            reverse("career-list"),
            data=json.dumps(sample_post_data),
            content_type="application/json",
        )

        assert response.status_code == status.HTTP_201_CREATED
        response_data = response.json()

        assert "id" in response_data
        assert response_data["username"] == sample_post_data["username"]
        assert response_data["title"] == sample_post_data["title"]
        assert response_data["content"] == sample_post_data["content"]
        assert "created_datetime" in response_data

        assert isinstance(response_data["id"], int)

    def test_create_post_missing_required_fields(self, client):
        incomplete_data = {"username": "testuser"}

        response = client.post(
            reverse("career-list"),
            data=json.dumps(incomplete_data),
            content_type="application/json",
        )

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_create_post_invalid_data_types(self, client):
        invalid_data = {"username": 123, "title": 456, "content": 789}

        response = client.post(
            reverse("career-list"),
            data=json.dumps(invalid_data),
            content_type="application/json",
        )

        assert response.status_code in [
            status.HTTP_400_BAD_REQUEST,
            status.HTTP_201_CREATED,
        ]

    def test_get_posts_list(self, client, create_post):
        response = client.get(reverse("career-list"))

        assert response.status_code == status.HTTP_200_OK
        posts = response.json()

        assert isinstance(posts, list)

        if posts:
            post = posts[0]

            assert "id" in post
            assert "username" in post
            assert "created_datetime" in post
            assert "title" in post
            assert "content" in post

            assert isinstance(post["id"], int)
            assert isinstance(post["username"], str)
            assert isinstance(post["title"], str)
            assert isinstance(post["content"], str)

    def test_get_empty_posts_list(self, client):
        response = client.get(reverse("career-list"))

        assert response.status_code == status.HTTP_200_OK
        posts = response.json()

        assert isinstance(posts, list)
        assert len(posts) == 0

    def test_update_post_success(self, client, create_post, sample_updated_data):
        create_response = create_post
        post_id = create_response.json()["id"]

        response = client.patch(
            reverse("career-detail", kwargs={"pk": post_id}),
            data=json.dumps(sample_updated_data),
            content_type="application/json",
        )

        assert response.status_code == status.HTTP_200_OK
        print(response.json())
        updated_post = response.json()

        assert updated_post["title"] == sample_updated_data["title"]
        assert updated_post["content"] == sample_updated_data["content"]

        assert updated_post["id"] == post_id
        assert updated_post["username"] == "testuser"
        assert "created_datetime" in updated_post

    def test_update_post_immutable_fields_ignored(self, client, create_post):
        create_response = create_post
        post_id = create_response.json()["id"]
        original_username = create_response.json()["username"]
        original_datetime = create_response.json()["created_datetime"]

        update_data_with_immutable = {
            "title": "New Title",
            "content": "New Content",
            "username": "hacker",
            "id": 999,
            "created_datetime": "2020-01-01T00:00:00Z",
        }

        response = client.patch(
            reverse("career-detail", kwargs={"pk": post_id}),
            data=json.dumps(update_data_with_immutable),
            content_type="application/json",
        )

        assert response.status_code == status.HTTP_200_OK
        updated_post = response.json()

        assert updated_post["username"] == original_username
        assert updated_post["id"] == post_id
        assert updated_post["created_datetime"] == original_datetime

        assert updated_post["title"] == "New Title"
        assert updated_post["content"] == "New Content"

    def test_update_nonexistent_post(self, client, sample_updated_data):
        response = client.patch(
            reverse("career-detail", kwargs={"pk": 99999}),
            data=json.dumps(sample_updated_data),
            content_type="application/json",
        )

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_delete_post_success(self, client, create_post):
        create_response = create_post
        post_id = create_response.json()["id"]

        response = client.delete(reverse("career-detail", kwargs={"pk": post_id}))

        assert response.status_code == status.HTTP_204_NO_CONTENT

        get_response = client.get(reverse("career-detail", kwargs={"pk": post_id}))
        assert get_response.status_code == status.HTTP_404_NOT_FOUND

    def test_delete_nonexistent_post(self, client):
        response = client.delete(reverse("career-detail", kwargs={"pk": 99999}))

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_post_data_structure(self, client, sample_post_data):
        response = client.post(
            reverse("career-list"),  # Fixed: was career-detail, should be career-list
            data=json.dumps(sample_post_data),
            content_type="application/json",
        )

        assert response.status_code == status.HTTP_201_CREATED
        post = response.json()

        required_fields = {
            "id": int,
            "username": str,
            "created_datetime": str,
            "title": str,
            "content": str,
        }

        for field, field_type in required_fields.items():
            assert field in post
            assert isinstance(post[field], field_type), (
                f"Field {field} should be {field_type}"
            )

    def test_retrieve_single_post(self, client, create_post):
        """Test retrieving a single post by ID"""
        create_response = create_post
        post_id = create_response.json()["id"]

        response = client.get(reverse("career-detail", kwargs={"pk": post_id}))

        assert response.status_code == status.HTTP_200_OK
        post = response.json()

        assert post["id"] == post_id
        assert "username" in post
        assert "title" in post
        assert "content" in post
        assert "created_datetime" in post


@pytest.mark.django_db
class TestCareersAPIPagination:
    def test_multiple_posts_retrieval(self, client):
        for i in range(3):
            client.post(
                reverse("career-list"),
                data=json.dumps(
                    {
                        "username": f"user{i}",
                        "title": f"Post {i}",
                        "content": f"Content {i}",
                    }
                ),
                content_type="application/json",
            )

        response = client.get(reverse("career-list"))

        assert response.status_code == status.HTTP_200_OK
        posts = response.json()

        assert isinstance(posts, list)
        assert len(posts) == 3

        for post in posts:
            assert all(
                key in post
                for key in ["id", "username", "title", "content", "created_datetime"]
            )
