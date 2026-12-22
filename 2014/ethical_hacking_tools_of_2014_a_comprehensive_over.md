---
id: hur-2014-lab-log
status: draft
archive_year: 2014
category: Security testing
labels:
- Security testing
- Log analysis
- AWK
description: Use a five-line web log to compare text searches with field checks, then work out why two failed requests might represent one person.
---

# How many requests failed? A security lab you can check by hand

Give five lines of a web log to two students. Ask how many requests returned a 403 response. One student gets three. The other gets two. Both can show you the exact lines their tools picked up.

This is a useful first practical for an ethical hacking class. It costs nothing, you can run it offline and you can settle the argument with a pencil.

## Write the question before opening a tool

A 403 is a server's refusal to fulfil a request. It says very little on its own about the intentions of whoever made it. Our question is narrow enough to check. How many times does the **response status** equal 403?

Use a new, empty directory on a Unix machine with a shell, grep and awk. Make this small teaching file. Each line contains a time, a request label, a path and a status. The labels identify individual requests.

```bash
cat > requests.txt <<'END'
09:10 a /index.html 200
09:11 b /staff 403
09:12 c /help/403.html 200
09:13 d /staff 403
09:14 e /contact 200
END
grep -c '403' requests.txt
awk '$4 == 403 {print $2, $3}' requests.txt
```

The first command after the sample counts matching lines. Expect **3**. The second splits each record at white space, checks the fourth field and prints the second and third fields for matches. You'll get `b /staff` and `d /staff`.

Request c is the interesting one. Somebody fetched the help page for a refusal and the server supplied it successfully. Your report will overstate the refusals by half if you include it. A search that took a fraction of a second just created a question that might take an administrator half an hour to answer.

## What if the log grows another column?

Put an extra word such as `GET` immediately before each path in your copy. Run both commands again. The text search still reports three. The field check now prints nothing because field four contains a path. An empty screen looks reassuring until you read one line of the new format.

For a real review, obtain the format definition from whoever runs the server. A quoted request can contain spaces, and an optional field can be absent. Pick a few records with known outcomes and verify that your reader puts the status in the right place. Keep those examples alongside the report so another reviewer can repeat the check.

## Two requests, how many people?

The sample can't tell you. A single browser might have retried the page, or two students might have followed the same stale bookmark. The request labels settle neither possibility.

I'd hand in a finding that says two of five requests were refused, both for /staff, and ask the site owner whether that page should be accessible to this class. That gives the owner a specific decision. Calling the lines two attempted break-ins would send the discussion in an entirely different direction.

Keep the practical on the sample file. Reading somebody else's logs or extending a class exercise to a live service requires a separate agreement covering permission, scope and the handling of personal information.

[HTTP 403 in RFC 7231](https://www.rfc-editor.org/rfc/rfc7231#section-6.5.3) · [GNU awk field selection](https://www.gnu.org/software/gawk/manual/gawk.html#Fields) · [NIST assessment guidance](https://csrc.nist.gov/pubs/sp/800/115/final)
