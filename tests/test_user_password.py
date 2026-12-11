import pytest

from gukgu import models


def create_user(admin_client, password):
    return admin_client.post(
        "/users/create",
        data={
            "username": "staff01",
            "password": password,
            "first_name": "Staff",
            "last_name": "One",
            "email": "staff01@example.com",
            "roles": ["user"],
        },
    )


@pytest.mark.parametrize(
    "password",
    ["Ab1!", "Abcdef1", "abcdefg1!", "Abcdefgh!", "Abcdefg12"],
)
def test_weak_password_cannot_create_user(admin_client, password):
    response = create_user(admin_client, password)
    assert response.status_code == 200
    assert models.User.objects(username="staff01").count() == 0


def test_strong_password_can_create_user(admin_client):
    response = create_user(admin_client, "Abcdef1!")
    assert response.status_code == 302
    user = models.User.objects(username="staff01").first()
    assert user.check_password("Abcdef1!")


def test_weak_reset_password_does_not_change_password(admin_client):
    user = models.User(username="staff01", roles=["user"])
    user.set_password("Oldpass1!")
    user.save()
    response = admin_client.post(
        f"/users/{user.id}/edit",
        data={"username": "staff01", "roles": ["user"], "reset_password": "short"},
    )
    assert response.status_code == 200
    user.reload()
    assert user.check_password("Oldpass1!")


def test_blank_reset_password_keeps_password(admin_client):
    user = models.User(username="staff01", roles=["user"])
    user.set_password("Oldpass1!")
    user.save()
    response = admin_client.post(
        f"/users/{user.id}/edit",
        data={"username": "staff01", "roles": ["user"], "reset_password": ""},
    )
    assert response.status_code == 302
    user.reload()
    assert user.check_password("Oldpass1!")