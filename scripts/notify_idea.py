"""Forward a fixed GitHub issue link, never author-supplied text, to #ideas."""

import json
import os
import re
from http.client import HTTPSConnection
from pathlib import Path

REPOSITORY = "PyLadiesKorea/pyladies-seoul-content"
GUILD = "1309839575342125066"
CHANNEL = "1309839575836790902"


def notify(event, webhook, connect=HTTPSConnection):
    issue = event.get("issue", {})
    number = issue.get("number")
    if (
        event.get("action") != "opened"
        or event.get("repository", {}).get("full_name") != REPOSITORY
        or issue.get("user", {}).get("type") != "User"
        or not issue.get("title", "").startswith(("[모임 제안] ", "[Meetup idea] "))
        or type(number) is not int
        or number < 1
    ):
        return
    if not webhook:
        print("::warning::IDEAS_WEBHOOK_URL is not configured. No message sent.")
        return
    match = re.fullmatch(
        r"https://discord\.com(/api/webhooks/\d{17,20}/[a-zA-Z0-9_-]+)", webhook
    )
    if not match:
        raise ValueError("Unexpected Discord webhook format")
    path = match.group(1)
    client = connect("discord.com", timeout=10)
    try:
        client.request("GET", path)
        target = client.getresponse()
        if target.status != 200:
            raise RuntimeError("Cannot verify the Discord channel")
        info = json.loads(target.read())
        if info.get("guild_id") != GUILD or info.get("channel_id") != CHANNEL:
            raise RuntimeError("The webhook is not for PyLadies Seoul #ideas")
        payload = {
            "content": (
                f"새 모임 제안이 올라왔어요. <https://github.com/{REPOSITORY}/issues/{number}>\n"
                "이 채널에서도 편하게 이야기를 이어 가세요. "
                "함께 정한 내용은 제안한 분도 볼 수 있도록 GitHub 이슈에 댓글로 남겨 주세요."
            ),
            "allowed_mentions": {"parse": []},
            "flags": 4,
        }
        client.request(
            "POST",
            path + "?wait=true",
            body=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        if client.getresponse().status != 200:
            raise RuntimeError("Discord did not confirm the notification")
    finally:
        client.close()


if __name__ == "__main__":
    data = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    try:
        notify(data, os.environ.get("IDEAS_WEBHOOK_URL", ""))
    except Exception:
        # Exceptions from an HTTP client can contain the webhook path.
        raise SystemExit("Could not confirm the #ideas notification") from None
