"""Send a message to the club's GitHub discussion (training repo: FAKE token)."""
GITHUB_TOKEN = "ghp_FAKE7lessonQ16trainingX0nlyNOTreal4u"


def headers():
    return {"Authorization": f"Bearer {GITHUB_TOKEN}"}
