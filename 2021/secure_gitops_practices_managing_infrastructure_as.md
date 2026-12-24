---
id: hur-2021-argocd-revert
status: draft
archive_year: 2021
category: GitOps
labels:
- GitOps
- Argo CD
- Kubernetes
- Git
description: Rehearse a selective Git revert when Argo CD self-healing restores a bad configuration. Keep the unrelated change that shipped after it.
---

# Argo CD keeps undoing the fix. Which Git commit should you revert?

An engineer raises the checkout service to four replicas during an incident. A few seconds later the dashboard shows one replica again. Another engineer puts it back to four. The same thing happens.

Open the Argo CD application and find its target revision, source path and sync policy. If automated sync and self-healing are enabled, the controller may be faithfully restoring the exact configuration you're trying to escape.

## The change you want is in the middle

Suppose the deployment repository has three commits. A sets the checkout service to four replicas. B reduces it to one for a quiet period. C corrects the service's owner label. The team wants four replicas and the new owner label.

Pointing the application back to A would undo both changes. Argo CD 2.1 also rules out its rollback operation while automated sync is enabled. A new Git commit that reverses B gives the controller a state the team actually wants.

Try the following in a fresh, empty directory with Git and a local author identity configured. This tiny exercise has no remote or cluster connection.

```bash
git init -q
echo 'replicas: 4' > scale.yaml
git add scale.yaml
git commit -qm 'Set normal capacity'
echo 'replicas: 1' > scale.yaml
git commit -qam 'Reduce overnight'
echo 'team: shop' > owner.yaml
git add owner.yaml
git commit -qm 'Correct owner'
git revert --no-edit HEAD~1
cat scale.yaml owner.yaml
```

You should see `replicas: 4` and `team: shop`. The history still contains the reduction and the reason it was reversed.

## What if C touched the same setting?

The revert may conflict. Read the intervening change and prepare a reviewed correction instead of automatically choosing one side. On a real repository identify the specific commit by its full revision. A relative reference like `HEAD~1` changes meaning when another teammate pushes.

Use the normal protected branch review process. Check the rendered manifest for the environment Argo CD watches. A staging overlay or a Helm value can override the base file you just fixed.

Finally compare the synced revision, ready replicas and customer error rate. If Git shows four but the live value keeps moving, check for another controller such as a Horizontal Pod Autoscaler before blaming the next person in the incident channel.

[Argo CD 2.1 sync and self-heal rules](https://raw.githubusercontent.com/argoproj/argo-cd/v2.1.0/docs/user-guide/auto_sync.md) · [Git revert](https://git-scm.com/docs/git-revert)
