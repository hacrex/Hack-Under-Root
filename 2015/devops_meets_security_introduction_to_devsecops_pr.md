---
id: hur-2015-git-archive
status: draft
archive_year: 2015
category: DevOps
labels:
- DevOps
- Git
- Release security
description: Build a sample release archive, find a tracked configuration file and add a small test that stops the build before the file leaves your machine.
---

# Why a file in .gitignore still ships in your release

The developer shows you a line in .gitignore. The release engineer shows you the same filename inside Friday's tar file. Both are looking at the right project.

Git remembers files you've already asked it to track. Adding an ignore rule later doesn't change the tree stored in a commit. If the release job packages that tree, the old decision wins.

Here is a small security check worth putting on a build machine. You can try the whole thing without a remote repository, a server or a real password.

## Give Git two different instructions

Use a fresh empty directory outside any other repository, with Git, a shell and tar available. Run the three blocks in order in a disposable shell, as the final check exits on failure. Use only the invented setting below. The identity options apply to the sample commit.

```bash
git init -q
printf 'colour=blue\n' > local.conf
git add local.conf
printf 'local.conf\n' > .gitignore
git add .gitignore
git -c user.name=Lab -c user.email=lab@example.org commit -qm sample
git ls-files
git archive --format=tar HEAD > release.tar
tar -tf release.tar
```

Both listings should contain `local.conf` and `.gitignore`. The first listing describes the index, the set of paths Git is preparing for a commit. The second describes the actual archive we built from HEAD, the current commit.

Why check both when they agree? Change just the staging area and you'll have your answer.

```bash
git rm --cached -- local.conf
git ls-files
cat local.conf
git archive --format=tar HEAD > second.tar
tar -tf second.tar
```

The file disappears from the index and stays on disk. The second archive still includes it. HEAD hasn't moved.

## Test the parcel at the door

Commit the removal in this scratch project, then build again. The following check examines the names inside the archive. It stops on a failed build or an unreadable archive before inspecting the list.

```bash
git -c user.name=Lab -c user.email=lab@example.org commit -qm separate
git archive --format=tar HEAD > final.tar || exit 1
tar -tf final.tar > names.txt || exit 1
if grep -Fxq 'local.conf' names.txt
then
  echo 'Stop release'
  exit 1
else
  result=$?
  [ "$result" -eq 1 ] || exit 1
  echo 'Root local.conf absent'
fi
```

That last message is deliberately narrow. A file under `config/local.conf` would have a different name. A job that copies the working directory instead of using git archive might put the local file straight back into the delivery. Run the check on what you actually ship. Where the contents are predictable, compare the complete listing with a reviewed list of permitted paths.

## If this happens outside the lab

Older commits and releases can retain a file you removed today. If a real credential went out, tell the service owner promptly and follow the team's revocation and replacement procedure. Don't paste the value into a ticket to prove you found it.

For the next build, ship an example configuration with dummy values and arrange for the deployment environment to supply the private settings. A colleague should be able to unpack the release and understand what to configure without learning a single working password.

[Git 2.5 ignore rules](https://github.com/git/git/blob/v2.5.0/Documentation/gitignore.txt) · [Git archive](https://github.com/git/git/blob/v2.5.0/Documentation/git-archive.txt) · [GNU grep exit status](https://www.gnu.org/software/grep/manual/grep.html#Exit-Status)
