# Hoang Tung Nguyen’s engineering notebook

## Add or edit an article on GitHub

Open the `content/articles` folder, choose **Add file → Create new file**, and give it a name ending in `.md`. Start with:

```markdown
Title: Measuring a control loop
Date: 2026-12-15
Summary: How I measured the time between control updates.

Write the article here using Markdown.
```

Commit to `main` (or merge a pull request). Pelican discovers the file automatically, lists it by date in Articles, and shows the latest three on the home page. Category and tags are optional. Upload illustrations to `content/images` and reference them with `![Description]({static}/images/filename.png)`.

To revise an article, edit its existing Markdown file in `content/`. Keep its category and slug stable to preserve the published address. If changing a title that has no explicit slug, add a `Slug:` line containing the old URL’s filename without `.html`. Update education and work experience in [the About page source](content/pages/about.md). Keep the newest entry first within each section.

## GitHub Pages

In repository **Settings → Pages**, select **GitHub Actions** as the build source. The Deploy to GitHub Pages workflow builds and publishes commits to `main`. Its target is <https://tung-nh.github.io/Tung_Blog/>. If the repository moves, update `SITEURL` in `publishconf.py`.

## Preview locally

In a Python virtual environment, run `python -m pip install 'pelican[markdown]==4.11.0'`, then `make html` and `make serve`. Open <http://localhost:8000/>. Rebuild after edits.
