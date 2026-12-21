import json
from pathlib import Path
import sys
from unittest.mock import Mock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import connect_test_blog as setup


def test_reject_web_or_untrusted_config(tmp_path):
    path = tmp_path / "oauth.json"
    for config in ({"web": {}}, {"installed": {"token_uri": "https://example.org"}}):
        path.write_text(json.dumps(config))
        with pytest.raises(SystemExit, match="Desktop client"):
            setup.authorize(path)


def test_verify_before_saving(monkeypatch, tmp_path):
    path = tmp_path / "oauth.json"
    path.write_text(json.dumps({"installed": {
        "client_id": "example.apps.googleusercontent.com", "client_secret": "dummy",
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token"}}))
    flow = Mock()
    service = Mock()
    monkeypatch.setattr(setup.InstalledAppFlow, "run_local_server", flow)
    monkeypatch.setattr(setup, "build", Mock(return_value=service))
    info = {"id": setup.BLOG, "url": "https://hackunderroot.blogspot.com/"}
    service.blogs().get().execute.return_value = info
    with pytest.raises(SystemExit, match="Unexpected blog"):
        setup.authorize(path)
    service.posts.assert_not_called()
    info["url"] = "https://" + setup.HOST
    assert setup.authorize(path) == flow.return_value
    service.posts().list.assert_called_once_with(
        blogId=setup.BLOG, view="ADMIN", status=["DRAFT"], maxResults=1, fetchBodies=False)
    service.posts().insert.assert_not_called()


def test_secrets_only_on_stdin(monkeypatch):
    run = Mock()
    monkeypatch.setattr(setup.subprocess, "run", run)
    setup.configure_github(Mock(client_id="id", client_secret="private", refresh_token="refresh"))
    assert len(run.call_args_list) == 5
    for call in run.call_args_list:
        assert call.args[0][4:8] == ["--repo", setup.REPO, "--env", "blogger-test"]
        assert "private" not in call.args[0] and "refresh" not in call.args[0]
    assert run.call_args_list[3].kwargs["input"] == "refresh"
