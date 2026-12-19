# Release checklist

- Run CI and inspect archive and theme audit artifacts. Static theme checks are not browser or SEO validation.
- Enrich incomplete articles and verify original dates; approve each article explicitly.
- Collect and review real HD images, especially 2013–2024; Openverse research helper does not download from arbitrary hosts.
- Enable GitHub Pages and verify image URLs.
- Configure Blogger OAuth against a separate test blog.
- Use persistent single-writer SQLite ledger outside ephemeral CI; back up with ledger_snapshot.snapshot. GitHub-hosted durable ledger is not yet implemented.
- Create one draft and verify duplicate checks and recovery.
- Test draft update and historical publishDate behavior using post_operations helpers on the test blog. Helpers are not wired to CLI or ledger transitions; do not use in production yet.
- Confirm published dates and URLs, then implement public publish/update ledger transitions and scheduled execution.
- Verify theme on mobile, Search Console sitemap/indexing, GA4 and AdSense ownership, ads.txt and consent. No account configuration performed.
- No GCS. No production publication without verification.
