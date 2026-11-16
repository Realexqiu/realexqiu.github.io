# realexqiu.github.io

Personal site / portfolio. Plain static HTML — no dependencies, no build toolchain.

## Editing

All content lives in **`content.py`**. Edit it, then regenerate:

```bash
python3 build.py
```

That rewrites `index.html` and everything in `projects/`. Never edit those files by
hand — they are generated and your changes will be overwritten.

### Adding a project

Append a dict to `PROJECTS` in `content.py`:

```python
{
    "slug": "my-project",            # becomes projects/my-project.html
    "title": "Project Title",
    "short": "One or two sentences for the card.",
    "period": "Spring 2027",
    "org": "Where you did it",
    "tags": ["Tag one", "Tag two"],
    "featured": True,                # True = big card at top; False = compact list
    "images": [("my-project-1.jpg", "Caption.")],   # files in assets/img/
    "links": {"Paper": "https://..."},
    "sections": [
        ("Heading", "<p>HTML body.</p>"),
    ],
},
```

Drop images in `assets/img/`. Resize anything over ~1500px wide before committing.

### Updating the CV

Export from Overleaf and overwrite `cv.pdf`. It is permanently linked at
`/cv.pdf`, so the URL on your resume and business cards never goes stale.

## Preview locally

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploying

Push to `main`. GitHub Pages serves the repo root automatically.
