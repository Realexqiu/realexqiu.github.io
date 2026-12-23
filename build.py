#!/usr/bin/env python3
"""Build the static site from content.py.  Usage:  python3 build.py"""

import os, shutil, html
from content import SITE, EDUCATION, EXPERIENCE, PUBLICATIONS, AWARDS, SKILLS, PROJECTS

OUT = os.path.dirname(os.path.abspath(__file__))


def page(title, body, depth=0, desc=""):
    """Wrap body content in the shared shell. depth=1 for files in projects/."""
    up = "../" * depth
    brand = f'<a class="home" href="{up}index.html">{SITE["name"]}</a>' if depth > 0 else '<span></span>'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc or SITE['tagline'])}">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<header class="site-head">
  <div class="wrap">
    {brand}
    <nav>
      <a href="{up}index.html#work">Work</a>
      <a href="{up}index.html#publications">Publications</a>
      <a href="{up}index.html#about">About</a>
      <a href="{up}cv.pdf">CV</a>
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="site-foot wrap">
  <span>&copy; 2026 {SITE['name']}</span>
  <span><a href="mailto:{SITE['email']}">{SITE['email']}</a></span>
</footer>
</body>
</html>
"""


def tags_html(tags):
    if not tags:
        return ""
    return '<div class="tags">' + "".join(f'<span class="tag">{t}</span>' for t in tags) + "</div>"


def build_index():
    featured = [p for p in PROJECTS if p.get("featured")]
    rest = [p for p in PROJECTS if not p.get("featured")]

    cards = []
    for p in featured:
        thumb_src = p.get("thumb") or (p["images"][0][0] if p["images"] else None)
        if thumb_src:
            if p.get("thumb_logo"):
                tcls = "thumb logo"
            elif p.get("thumb_contain"):
                tcls = "thumb contain"
            else:
                tcls = "thumb"
            bg = f' style="background:{p["thumb_bg"]}"' if p.get("thumb_bg") else ""
            thumb = f'<div class="{tcls}"{bg}><img src="assets/img/{thumb_src}" alt="" loading="lazy"></div>'
        else:
            thumb = f'<div class="thumb ph"><span>{p["org"]}</span></div>'
        cards.append(f"""<a class="card" href="projects/{p['slug']}.html">
  {thumb}
  <div class="body">
    <div class="card-top"><span class="org">{p['org']}</span><span class="period">{p['period']}</span></div>
    <h3>{p['title']}</h3>
    <p>{p['short']}</p>
    {tags_html(p.get('tags', [])[:3])}
  </div>
</a>""")

    rows = []
    for p in rest:
        rows.append(f"""<a class="row" href="projects/{p['slug']}.html">
  <span><span class="t">{p['title']}</span><br><span class="d">{p['short']}</span></span>
  <span class="y">{p['period']}</span>
</a>""")

    pubs = []
    for b in PUBLICATIONS:
        links = " ".join(f'<a href="{u}">{n}</a>' for n, u in b.get("links", {}).items())
        note = f' <span class="venue">({b["note"]})</span>' if b.get("note") else ""
        pubs.append(f"""<div class="pub">
  <h3>{b['title']}</h3>
  <p class="authors">{b['authors']}{note}</p>
  <div class="venue">{b['venue']}, {b['year']}</div>
  <div class="plinks">{links}</div>
</div>""")

    edu = "".join(f"""<div class="entry">
  <span class="left"><strong>{e['school']}</strong><br><span class="sub">{e['detail']}</span></span>
  <span class="right">{e['period']}<br>{e['where']}</span>
</div>""" for e in EDUCATION)

    exp = "".join(f"""<div class="entry">
  <span class="left"><strong>{e['role']}</strong><br><span class="sub">{e['org']}</span></span>
  <span class="right">{e['period']}<br>{e['where']}</span>
</div>""" for e in EXPERIENCE)

    awards = "".join(f"""<div class="entry">
  <span class="left"><strong>{a['name']}</strong><br><span class="sub">{a['detail']}</span></span>
  <span class="right">{a['year']}</span>
</div>""" for a in AWARDS)

    skills = "".join(f'<div class="srow"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in SKILLS)

    links = "".join(f'<a href="{u}">{n}</a>' for n, u in SITE["links"].items())

    photo = f'<img class="hero-photo" src="assets/img/{SITE["photo"]}" alt="{html.escape(SITE["name"])}">' if SITE.get("photo") else ""
    bio_html = (
        '<div class="bio">'
        + ''.join('<p>' + s.strip() + '</p>' for s in SITE['bio'].strip().split('\n\n'))
        + '</div>'
    ) if SITE.get("bio", "").strip() else ""

    body = f"""<div class="hero">
  <div class="hero-text">
    <h1>{SITE['name']}</h1>
    <p class="tagline">{SITE['tagline']}</p>
    {bio_html}
    <div class="linkrow">
      <a class="primary" href="cv.pdf">Curriculum Vitae (PDF)</a>
      <a href="mailto:{SITE['email']}">Email</a>
      {links}
    </div>
  </div>
  {photo}
</div>

<section id="work">
  <h2>Selected work</h2>
  <div class="cards">{''.join(cards)}</div>
</section>

<section id="more">
  <h2>More projects</h2>
  <div class="rows">{''.join(rows)}</div>
</section>

<section id="publications">
  <h2>Publications</h2>
  {''.join(pubs)}
</section>

<section id="about">
  <h2>Education</h2>
  {edu}
</section>

<section>
  <h2>Experience</h2>
  {exp}
</section>

<section class="skills">
  <h2>Skills</h2>
  <dl>{skills}</dl>
</section>

<section>
  <h2>Awards</h2>
  {awards}
</section>
"""
    return page(f"{SITE['name']} — Robotics", body, depth=0)


def build_project(p):
    figs = "".join(f"""<figure>
  <img src="../assets/img/{src}" alt="{html.escape(cap)}" loading="lazy">
  <figcaption>{cap}</figcaption>
</figure>""" for src, cap in p["images"])

    bento = ""
    if p.get("bento"):
        cards = []
        for item in p["bento"]:
            kind = item["type"]
            span = item.get("span", "span-6")
            media_cls = item.get("media_class", "ratio-16x9")
            label = f'<span class="bento-label">{item["label"]}</span>' if item.get("label") else ""
            cap = item["caption"]
            if kind == "video":
                inner = f"""<video controls playsinline preload="metadata">
      <source src="../assets/video/{item['src']}" type="video/mp4">
    </video>"""
            elif kind == "youtube":
                params = ["rel=0"]
                if item.get("start") is not None:
                    params.append(f"start={item['start']}")
                if item.get("end") is not None:
                    params.append(f"end={item['end']}")
                if item.get("poster"):
                    embed_url = f"https://www.youtube-nocookie.com/embed/{item['src']}?autoplay=1&amp;" + "&amp;".join(params)
                    inner = f"""<button type="button" class="yt-facade" data-embed="{embed_url}" aria-label="Play {html.escape(item.get('label', cap))}">
      <img src="../assets/img/{item['poster']}" alt="{html.escape(cap)}" loading="lazy">
      <span class="yt-play" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="#fff"><path d="M8 5v14l11-7z"/></svg></span>
    </button>"""
                else:
                    q = "?" + "&".join(params)
                    inner = f"""<iframe src="https://www.youtube-nocookie.com/embed/{item['src']}{q}" title="{html.escape(cap)}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>"""
            else:
                inner = f"""<a href="../assets/img/{item['src']}" target="_blank" rel="noopener">
      <img src="../assets/img/{item['src']}" alt="{html.escape(cap)}" loading="lazy">
    </a>"""
            cards.append(f"""<figure class="bento-card {span}">
  <div class="bento-media {media_cls}">
    {inner}
  </div>
  <figcaption>{label}{cap}</figcaption>
</figure>""")
        bento = f'<div class="bento">\n' + "\n".join(cards) + "\n</div>"
        if any(item.get("type") == "youtube" and item.get("poster") for item in p["bento"]):
            bento += """
<script>
document.querySelectorAll('.yt-facade').forEach(btn => {
  btn.addEventListener('click', () => {
    const f = document.createElement('iframe');
    f.src = btn.dataset.embed;
    f.title = btn.getAttribute('aria-label') || 'Video';
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    f.allowFullscreen = true;
    btn.replaceWith(f);
  });
});
</script>"""

    links = ""
    if p.get("links"):
        links = '<div class="linkrow">' + "".join(
            f'<a href="{u}">{n}</a>' for n, u in p["links"].items()) + "</div>"

    secs = "".join(f"<h2>{h}</h2>\n{b.strip()}\n" for h, b in p["sections"])

    body = f"""<a class="back" href="../index.html">&larr; All work</a>
<div class="proj-head">
  <h1>{p['title']}</h1>
  <p class="meta">{p['org']} &middot; {p['period']}</p>
  {tags_html(p.get('tags', []))}
  {links}
</div>
{bento}
{figs}
<div class="proj-body">
{secs}
</div>
"""
    return page(f"{p['title']} — {SITE['name']}", body, depth=1, desc=p["short"])


def main():
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(build_index())
    os.makedirs(os.path.join(OUT, "projects"), exist_ok=True)
    for p in PROJECTS:
        with open(os.path.join(OUT, "projects", p["slug"] + ".html"), "w") as f:
            f.write(build_project(p))
    print(f"Built index.html + {len(PROJECTS)} project pages.")


if __name__ == "__main__":
    main()
