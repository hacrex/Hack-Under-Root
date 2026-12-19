# Approved photos on GitHub Pages

Use Settings → Pages → GitHub Actions as the source. The image-hosting workflow deploys from main. Review the Pages environment before enabling deployment. No external bucket is required.

Run `python scripts/build_image_site.py` in a clean checkout. The builder creates a new _image_site directory and copies only approved, hash-verified covers. Check for a correctly typed JPEG or PNG at the corresponding HTTPS URL under https://hacrex.github.io/Hack-Under-Root/assets/images/ after deployment. The Blogger client checks the response type, decodes the image and compares its SHA-256 before submitting the draft. A local build alone does not confirm that hosting is active.
