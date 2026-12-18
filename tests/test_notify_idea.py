import json
import unittest
from pathlib import Path
from unittest.mock import MagicMock

from scripts.notify_idea import notify

WEBHOOK = "https://discord.com/api/webhooks/123456789012345678/local-test"
REPO = "PyLadiesKorea/pyladies-seoul-content"


def event(**overrides):
    return {
        "action": "opened",
        "repository": {"full_name": REPO},
        "issue": {
            "number": 42,
            "title": "[모임 제안] @everyone https://untrusted.invalid",
            "user": {"type": "User"},
            "body": "untrusted text",
            **overrides,
        },
    }


def response(status, **data):
    result = MagicMock(status=status)
    result.read.return_value = json.dumps(data).encode()
    return result


class IdeaTests(unittest.TestCase):
    def test_workflow_does_not_listen_for_pr_or_edits(self):
        workflow = (
            Path(__file__).resolve().parents[1] / ".github/workflows/notify-idea.yml"
        ).read_text()
        self.assertIn("issues:", workflow)
        self.assertIn("types: [opened]", workflow)
        self.assertNotIn("pull_request", workflow)
        self.assertNotIn("write", workflow)

    def test_only_new_user_proposals_in_the_content_repo(self):
        client = MagicMock()
        for other in (
            event(title="A bug"),
            event(user={"type": "Bot"}),
            event(number="http://bad"),
            {**event(), "action": "edited"},
            {**event(), "repository": {"full_name": "elsewhere"}},
        ):
            notify(other, WEBHOOK, client)
        notify(event(), "", client)
        client.assert_not_called()

    def test_connects_direct_messages_are_not_sent_twice(self):
        client = MagicMock()
        for title in (
            "[Connects 모임 제안] 스터디",
            "[Connects Meetup idea] Study group",
        ):
            notify(event(title=title), WEBHOOK, client)
        client.assert_not_called()

    def test_wrong_channel_does_not_receive_an_idea(self):
        client = MagicMock()
        client.return_value.getresponse.return_value = response(
            200, guild_id="1309839575342125066", channel_id="other"
        )
        with self.assertRaises(RuntimeError):
            notify(event(), WEBHOOK, client)
        self.assertEqual(client.return_value.request.call_count, 1)

    def test_one_fixed_link_no_user_content_no_mentions(self):
        for prefix in ("[모임 제안]", "[Meetup idea]"):
            client = MagicMock()
            connection = client.return_value
            connection.getresponse.side_effect = [
                response(
                    200,
                    guild_id="1309839575342125066",
                    channel_id="1309839575836790902",
                ),
                response(200, id="123"),
            ]
            notify(event(title=prefix + " @everyone"), WEBHOOK, client)
            self.assertEqual(connection.request.call_count, 2)
            call = connection.request.call_args
            self.assertEqual(call.args[0], "POST")
            data = json.loads(call.kwargs["body"])
            self.assertEqual(data["allowed_mentions"], {"parse": []})
            self.assertIn("https://github.com/" + REPO + "/issues/42", data["content"])
            self.assertIn("이 채널", data["content"])
            self.assertNotIn("everyone", data["content"])
            self.assertNotIn("untrusted", data["content"])

    def test_does_not_leak_credentials_on_failure(self):
        client = MagicMock()
        client.return_value.getresponse.return_value = response(401, error=WEBHOOK)
        with self.assertRaises(RuntimeError) as caught:
            notify(event(), WEBHOOK, client)
        self.assertNotIn(WEBHOOK, str(caught.exception))
        with self.assertRaises(ValueError):
            notify(event(), "https://example.com/other", client)
