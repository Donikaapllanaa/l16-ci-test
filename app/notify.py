"""Send a message to the club's GitHub discussion. The token comes from the environment."""
import os


def headers():
    return {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}
