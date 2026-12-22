---
id: hur-2016-bash-build-log
status: draft
archive_year: 2016
category: DevOps
labels:
- DevOps
- Bash
- Continuous integration
description: Make a failed test turn a build green in a disposable Bash session. Compare pipefail with PIPESTATUS and check what the release job actually sees.
---

# The release passed because tee wrote the log

A test fails at 11:42. The build server saves every line of the failure in a text file. A minute later the deployment job starts.

The first thing I'd look for in the build script is a vertical bar followed by `tee`. It's a convenient way of displaying a test report and keeping a copy. It's also a very easy way to ask the wrong program whether your tests passed.

## A release job small enough to break on purpose

Open a fresh Bash session in an empty directory. Use Bash for these examples, even if your build server normally starts scripts with /bin/sh. The function below stands in for a check that rejects a release because it contains an unexpected configuration file. It prints a reason and returns 7.

```bash
check_release() {
    printf 'Unexpected file in package\n'
    return 7
}
set +e
set +o pipefail
check_release | tee report.txt
printf 'Job received %s\n' "$?"
```

Expect to see the rejection followed by `Job received 0`. The pipe carried text from the check to tee. The check failed. Tee read its input, wrote the report and exited successfully. With the default Bash rule, the status of the last program becomes the status of the pipeline.

The build server doesn't have to misread a single character for this to go wrong. It can ignore the text altogether and trust the zero.

## Give failure a way out of the pipe

In the same disposable session, enable pipefail and repeat the experiment.

```bash
set -o pipefail
check_release | tee report.txt
printf 'Job received %s\n' "$?"
check_release | tee report.txt
printf 'Check and logger returned %s\n' "${PIPESTATUS[*]}"
```

This time you should see 7 for the pipeline and then the pair `7 0`. The second run is deliberate. Printing the previous result is itself a command and changes what Bash remembers. Capture PIPESTATUS immediately when you need the individual answers.

What if both programs fail? With pipefail the rightmost non-zero status wins. If the disk fills while tee is writing, the number passed back might describe the logging failure. Keep both results when you need to decide whether to call the developer or the machine operator.

## One last opportunity to lose the failure

Try putting those demonstration lines in a script. The final printf can succeed, making the script itself finish with zero. Your pipeline now reports a failure correctly and the job still passes.

In the real job, make the decision explicit. In the scratch session, run this version inside parentheses so the exit affects only the subshell.

```bash
(
  set -o pipefail
  check_release | tee report.txt || exit "$?"
  echo 'Ready to package'
)
printf 'Subshell returned %s\n' "$?"
```

The packaging message should be absent and the subshell should return 7. In a build script, put the guard in the job's own shell and let that failure reach the runner.

Keep the deliberately failing check in a test of the build configuration. A green build proves very little about a release gate until you've seen it refuse a bad package.

[Bash pipeline status and PIPESTATUS](https://man7.org/linux/man-pages/man1/bash.1.html) · [GNU tee](https://man7.org/linux/man-pages/man1/tee.1.html)
