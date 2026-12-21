"""Authorize the private test blog locally. Never publish or log credentials."""
import argparse
import json
import os
from pathlib import Path
import subprocess
from urllib.parse import urlsplit

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

BLOG = "7341957958867105577"
HOST = "hackunderroot-test.blogspot.com"
REPO = "github.com/hacrex/Hack-Under-Root"
ROOT = Path(__file__).resolve().parents[1]
SCOPE = "https://www.googleapis.com/auth/blogger"


def pick_client():
    from tkinter import Tk, filedialog
    root = Tk()
    root.withdraw()
    try:
        name = filedialog.askopenfilename(title="Select Google Desktop OAuth JSON",
                                          initialdir=str(Path.home() / "Downloads"),
                                          filetypes=[("Desktop client", "*.json")])
    finally:
        root.destroy()
    if not name:
        raise SystemExit("Cancelled.")
    return Path(name)


def authorize(path):
    if path.resolve().is_relative_to(ROOT):
        raise SystemExit("Move the Desktop JSON outside the checkout.")
    client = json.loads(path.read_text(encoding="utf-8")).get("installed", {})
    if (client.get("auth_uri") != "https://accounts.google.com/o/oauth2/auth"
            or client.get("token_uri") != "https://oauth2.googleapis.com/token"
            or not client.get("client_id", "").endswith(".apps.googleusercontent.com")
            or not client.get("client_secret")):
        raise SystemExit("Select the original Google Desktop client JSON.")
    flow = InstalledAppFlow.from_client_config(
        {"installed": client}, [SCOPE], autogenerate_code_verifier=True)
    creds = flow.run_local_server(
        host="127.0.0.1", port=0, timeout_seconds=300, access_type="offline",
        prompt="consent", authorization_prompt_message="Approve in your browser.",
        success_message="Return to your terminal for the test blog check.")
    if not creds.refresh_token:
        raise SystemExit("No refresh token. Check consent and retry.")
    service = build("blogger", "v3", credentials=creds, cache_discovery=False)
    info = service.blogs().get(blogId=BLOG).execute(num_retries=2)
    if info["id"] != BLOG or urlsplit(info["url"]).hostname != HOST:
        raise SystemExit("Unexpected blog. No credentials saved.")
    service.posts().list(blogId=BLOG, view="ADMIN", status=["DRAFT"],
                         maxResults=1, fetchBodies=False).execute(num_retries=2)
    return creds


def configure_github(creds):
    target = ["--repo", REPO, "--env", "blogger-test"]
    for name, value in {
        "BLOGGER_BLOG_ID": BLOG, "BLOGGER_CLIENT_ID": creds.client_id,
        "BLOGGER_CLIENT_SECRET": creds.client_secret,
        "BLOGGER_REFRESH_TOKEN": creds.refresh_token,
    }.items():
        subprocess.run(["gh", "secret", "set", name, *target], input=value,
                       text=True, check=True, capture_output=True)
    subprocess.run(["gh", "variable", "set", "BLOGGER_TEST_HOST", *target,
                    "--body", HOST], check=True, capture_output=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-json", type=Path)
    parser.add_argument("--github-test", action="store_true",
                        help="Replace Blogger credentials in Hack-Under-Root's blogger-test environment")
    args = parser.parse_args()
    output = Path.home() / ".hack-under-root" / "test-token.json"
    if args.github_test:
        subprocess.run(["gh", "auth", "status", "--hostname", "github.com"],
                       check=True, capture_output=True)
    elif output.exists() or output.resolve().is_relative_to(ROOT):
        raise SystemExit("Existing or unsafe token path. Move the token to a private backup first.")
    creds = authorize(args.client_json or pick_client())
    print("Verified test blog and draft access. No posts changed.")
    if args.github_test:
        configure_github(creds)
        print("Blogger credentials configured in blogger-test. Check ledger setup separately.")
    else:
        output.parent.mkdir(mode=0o700, exist_ok=True)
        data = creds.to_json(strip=["token"])
        fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(data)
        print("Saved private credentials in ~/.hack-under-root/test-token.json")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError:
        raise SystemExit("Check gh login and environment permissions. Settings may be partial.") from None
    except Exception as exc:
        raise SystemExit(f"Setup failed ({type(exc).__name__}). Check Desktop JSON, test user and API access.") from None
