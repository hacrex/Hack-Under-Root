"""Interactive local OAuth bootstrap. Never run in public CI logs."""
import argparse
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--client-json",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    output=Path(a.output).expanduser().resolve()
    if output.is_relative_to(Path.cwd().resolve()): p.error("Save credentials outside the repository")
    flow=InstalledAppFlow.from_client_secrets_file(a.client_json,["https://www.googleapis.com/auth/blogger"])
    creds=flow.run_local_server(port=0,access_type="offline",prompt="consent")
    if not creds.refresh_token: raise SystemExit("No refresh token returned")
    import os
    fd=os.open(output,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w") as f: f.write(creds.to_json())
    print("Credentials saved outside repository; keep private.")
