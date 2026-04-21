# This IS A TEST FILE FOR THE api AT HTTPS://randomuser.me/api/ 
# Contains a mix of positive tests, edge cases, and negative tests to validate the API"s response under various conditions
import requests
import pytest
import logging

logger = logging.getLogger(__name__)

BASE_URL = "https://randomuser.me/api/"


# positive cases

def test_basic_user_fetch():
    logger.info("Sending GET request to %s", BASE_URL)
    r = requests.get(BASE_URL)
    logger.debug("Response status: %s", r.status_code)

    assert r.status_code == 200

    data = r.json()
    assert "results" in data, "response should always have a results key"

    user = data["results"][0]
    logger.debug("User returned: %s %s (%s)", user["name"]["first"], user["name"]["last"], user["email"])

    assert "name" in user
    assert "email" in user
    assert "gender" in user
    assert user["name"]["first"] != ""
    assert user["name"]["last"] != ""
    assert "@" in user["email"], f"email doesn't look right: {user['email']}"
    logger.info("test_basic_user_fetch passed")


def test_gender_filter_returns_correct_gender():
    logger.info("Requesting female users from %s", BASE_URL)
    r = requests.get(BASE_URL, params={"gender": "female"})
    logger.debug("Response status: %s", r.status_code)

    assert r.status_code == 200

    user = r.json()["results"][0]
    logger.debug("Gender returned: %s", user["gender"])
    assert user["gender"] == "female", f"asked for female but got: {user['gender']}"
    logger.info("test_gender_filter_returns_correct_gender passed")


# edge cases

def test_seed_gives_back_same_person_consistently():
    seed_params = {"seed": "qatest2024"}
    logger.info("Testing seed consistency with params: %s", seed_params)

    first_run = requests.get(BASE_URL, params=seed_params).json()["results"][0]
    logger.debug("First run email: %s", first_run["email"])

    second_run = requests.get(BASE_URL, params=seed_params).json()["results"][0]
    logger.debug("Second run email: %s", second_run["email"])

    assert first_run["email"] == second_run["email"], "same seed should always return the same user"
    assert first_run["name"]["first"] == second_run["name"]["first"]
    logger.info("test_seed_gives_back_same_person_consistently passed")


def test_max_results_boundary():
    logger.info("Requesting 5000 results (documented upper limit)")
    r = requests.get(BASE_URL, params={"results": 5000})
    logger.debug("Response status: %s", r.status_code)

    assert r.status_code == 200

    returned = r.json()["results"]
    logger.debug("Results returned: %d", len(returned))
    assert len(returned) == 5000, f"expected 5000 users back, got {len(returned)}"
    logger.info("test_max_results_boundary passed")


if __name__ == "__main__":
    pytest.main([__file__, "-v"]) # type: ignore