#!/usr/bin/env python3
"""Generate README.md and site/index.html from data/models.yaml.

Usage:
    python scripts/build.py          # validate + generate
    python scripts/build.py --check  # validate only
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "models.yaml"
TEMPLATES = ROOT / "templates"
README_OUT = ROOT / "README.md"
SITE_OUT = ROOT / "site" / "index.html"
# Card images referenced by the optional `image` field; copied next to the site as site/assets/.
ASSETS = ROOT / "assets"

# "owner/name"; GitHub Actions sets GITHUB_REPOSITORY, so forks get their own URLs.
REPO = os.environ.get("GITHUB_REPOSITORY", "ryhara/awesome-hand-model")

TYPES = ("conference", "journal", "workshop", "preprint", "tech report")

# Controlled vocabularies, in display order, with the description shown in the README legend.
# `category`: how the geometry is represented (exactly one per model; sections of the README).
CATEGORIES = {
    "mesh": (
        "Parametric mesh models",
        "Fixed-topology template mesh driven by low-dimensional parameters "
        "(typically PCA shape space + linear blend skinning + pose correctives).",
    ),
    "neural": (
        "Neural mesh models",
        "Explicit surface (mesh / Gaussians) whose identity- and pose-dependent deformation "
        "is produced by a neural network.",
    ),
    "implicit": (
        "Neural implicit models",
        "Surface defined by a neural field (occupancy / signed distance / radiance) instead of a fixed-topology mesh.",
    ),
}
# `parts`: which body parts the model covers.
PARTS = {
    "hand": "hand (wrist to fingertips)",
    "arm": "forearm / arm",
    "body": "full body",
    "face": "face / head with expressions",
}
# `components`: what the model actually represents.
COMPONENTS = {
    "joint": "kinematic skeleton (joint locations / rotations)",
    "mesh": "outer surface geometry",
    "bone": "anatomical bone geometry",
    "muscle": "muscle geometry",
    "texture": "skin appearance (albedo / normal / specular maps, colors, radiance)",
}
# `specs` keys in display order -> label.
SPECS = {
    "vertices": "vertices",
    "faces": "faces",
    "joints": "joints",
    "shape": "shape params",
    "pose": "pose params",
}
# Link keys in display order -> label.
LINKS = {"doi": "DOI", "project": "Project", "arxiv": "arXiv", "code": "Code"}
REQUIRED = ("name", "title", "authors", "venue", "year", "type", "category", "parts", "components")
ALLOWED = set(REQUIRED) | set(LINKS) | {"specs", "tags", "image"}

URL_RE = re.compile(r"^https?://\S+$")
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")
ARXIV_RE = re.compile(r"^(\d{4}\.\d{4,5}|[a-z\-]+(\.[A-Z]{2})?/\d{7})(v\d+)?$")


def normalize_link(key: str, value: str) -> str | None:
    """Return a full URL for a link field, or None if the value is invalid."""
    if URL_RE.match(value):
        return value
    if key == "doi" and DOI_RE.match(value):
        return f"https://doi.org/{value}"
    if key == "arxiv" and ARXIV_RE.match(value):
        return f"https://arxiv.org/abs/{value}"
    return None


def load_models() -> list[dict]:
    # BaseLoader keeps every scalar as a string, so an unquoted arXiv ID such as
    # 2505.19160 is not parsed as a float (which would drop the trailing zero).
    raw = yaml.load(DATA.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    if not isinstance(raw, list):
        sys.exit(f"{DATA.name}: top level must be a list of models")

    errors: list[str] = []
    models: list[dict] = []
    seen: dict[str, int] = {}

    def check_vocab(where: str, entry: dict, key: str, vocab: dict) -> list[str]:
        value = entry.get(key, [])
        if not isinstance(value, list) or not value or not all(isinstance(v, str) for v in value):
            errors.append(f"{where}: '{key}' must be a non-empty list")
            return []
        chosen = {v.strip() for v in value}
        for v in sorted(chosen - set(vocab)):
            errors.append(f"{where}: unknown {key} '{v}' (allowed: {', '.join(vocab)})")
        # Keep vocabulary order so the tags are stable across entries.
        return [v for v in vocab if v in chosen]

    for i, entry in enumerate(raw, start=1):
        if not isinstance(entry, dict):
            errors.append(f"#{i}: entry must be a mapping")
            continue
        where = f"#{i} ({str(entry.get('name', '?'))[:50]})"
        n_errors = len(errors)

        for key in REQUIRED:
            if not entry.get(key):
                errors.append(f"{where}: missing required field '{key}'")
        for key in sorted(set(entry) - ALLOWED):
            errors.append(f"{where}: unknown field '{key}'")

        authors = entry.get("authors", [])
        if not isinstance(authors, list) or not all(isinstance(a, str) and a.strip() for a in authors):
            errors.append(f"{where}: 'authors' must be a list of names")
        tags = entry.get("tags", [])
        if not isinstance(tags, list) or not all(isinstance(t, str) and t.strip() for t in tags):
            errors.append(f"{where}: 'tags' must be a list of strings")
        for key in ("name", "title", "venue", "year", "type", "category", *LINKS):
            if key in entry and not isinstance(entry[key], str):
                errors.append(f"{where}: '{key}' must be a single value")

        parts = check_vocab(where, entry, "parts", PARTS)
        components = check_vocab(where, entry, "components", COMPONENTS)
        if entry.get("category") and entry["category"] not in CATEGORIES:
            errors.append(f"{where}: 'category' must be one of {', '.join(CATEGORIES)}")

        specs = entry.get("specs", {})
        if not isinstance(specs, dict) or not all(isinstance(v, str) for v in specs.values()):
            errors.append(f"{where}: 'specs' must be a mapping of single values")
            specs = {}
        for key in sorted(set(specs) - set(SPECS)):
            errors.append(f"{where}: unknown specs key '{key}' (allowed: {', '.join(SPECS)})")

        year = str(entry.get("year", ""))
        if entry.get("year") and not re.fullmatch(r"(19|20)\d{2}", year):
            errors.append(f"{where}: 'year' must be a 4-digit year, got '{year}'")
        if entry.get("type") and entry["type"] not in TYPES:
            errors.append(f"{where}: 'type' must be one of {', '.join(TYPES)}")

        links = {}
        for key in LINKS:
            value = entry.get(key)
            if not isinstance(value, str) or not value:
                continue
            url = normalize_link(key, value.strip())
            if url is None:
                errors.append(f"{where}: invalid '{key}' value '{value}'")
            else:
                links[key] = url

        # `image`: a full URL, or a file under assets/ (written as "assets/<file>").
        image = entry.get("image")
        if image is not None:
            if not isinstance(image, str) or not image.strip():
                errors.append(f"{where}: 'image' must be a single value")
            elif not URL_RE.match(image.strip()):
                path = (ROOT / image.strip()).resolve()
                if ASSETS.resolve() not in path.parents or not path.is_file():
                    errors.append(f"{where}: image '{image}' is neither a URL nor an existing file under assets/")

        if len(errors) > n_errors:
            continue

        # Several models may come from one paper (MANO and SMPL+H), so names, not titles, must be unique.
        name = " ".join(entry["name"].split())
        norm = re.sub(r"[^a-z0-9+]+", "", name.lower())
        if norm in seen:
            errors.append(f"{where}: duplicate name (same as #{seen[norm]})")
            continue
        seen[norm] = i

        models.append(
            {
                "name": name,
                "title": " ".join(entry["title"].split()),
                "authors": [a.strip() for a in authors],
                "venue": entry["venue"].strip(),
                "year": int(year),
                "type": entry["type"],
                "category": entry["category"],
                "parts": parts,
                "components": components,
                "specs": {k: specs[k].strip() for k in SPECS if k in specs},
                "tags": [t.strip() for t in tags],
                "links": links,
                **({"image": image.strip()} if image else {}),
            }
        )

    if errors:
        sys.exit(f"{DATA.name}: {len(errors)} error(s)\n  " + "\n  ".join(errors))

    # Oldest first inside a category, so each section reads as a lineage; sorted() is
    # stable, so file order is kept within a year.
    return sorted(models, key=lambda m: m["year"])


def md_escape(text: str) -> str:
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", text)


def anchor(heading: str) -> str:
    """GitHub's anchor for a Markdown heading."""
    return re.sub(r"[^a-z0-9 _-]", "", heading.lower()).replace(" ", "-")


def code_tags(values: list[str]) -> str:
    return " ".join(f"`{v}`" for v in values)


def link_list(m: dict) -> str:
    return " ".join(f"[[{label}]]({m['links'][key]})" for key, label in LINKS.items() if key in m["links"])


def render_model(m: dict) -> str:
    """One list entry: the model name first and bold, then the paper it comes from."""
    tags = f"Parts: {code_tags(m['parts'])} · Components: {code_tags(m['components'])}"
    links = link_list(m)
    return "\n".join(
        [
            f"- **{md_escape(m['name'])}** · `{m['venue']} {m['year']}` · {md_escape(m['title'])}  ",
            f"  {md_escape(', '.join(m['authors']))}  ",
            f"  {links} · {tags}" if links else f"  {tags}",
        ]
    )


def render_sections(models: list[dict]) -> str:
    blocks = []
    for category, (heading, _) in CATEGORIES.items():
        subset = [m for m in models if m["category"] == category]
        if subset:
            blocks.append(f"### {heading}\n\n" + "\n\n".join(render_model(m) for m in subset))
    return "\n\n".join(blocks)


def render_readme(models: list[dict], site_url: str) -> str:
    toc = " · ".join(
        f"[{heading}](#{anchor(heading)}) ({n})"
        for category, (heading, _) in CATEGORIES.items()
        if (n := sum(m["category"] == category for m in models))
    )
    values = {
        "SITE_URL": site_url,
        "REPO_URL": f"https://github.com/{REPO}",
        "COUNT": str(len(models)),
        "TOC": toc,
        "MODELS": render_sections(models),
    }
    out = (TEMPLATES / "README.md.tmpl").read_text(encoding="utf-8")
    for key, value in values.items():
        out = out.replace("{{" + key + "}}", value)
    return out


def render_site(models: list[dict]) -> str:
    def js(value) -> str:
        # "</" must not appear inside an inline <script>.
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    out = (TEMPLATES / "index.html.tmpl").read_text(encoding="utf-8")
    return (
        out.replace("__REPO_URL__", f"https://github.com/{REPO}")
        .replace("__LINK_LABELS__", js(LINKS))
        .replace("__CATEGORIES__", js(CATEGORIES))
        .replace("__PARTS__", js(PARTS))
        .replace("__COMPONENTS__", js(COMPONENTS))
        .replace("__SPECS__", js(SPECS))
        .replace("__MODELS__", js(models))
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="validate data/models.yaml without writing files")
    args = parser.parse_args()

    models = load_models()
    if args.check:
        print(f"OK: {len(models)} models")
        return

    owner, name = REPO.split("/", 1)
    site_url = f"https://{owner.lower()}.github.io/{name}/"

    README_OUT.write_text(render_readme(models, site_url), encoding="utf-8")
    SITE_OUT.parent.mkdir(parents=True, exist_ok=True)
    SITE_OUT.write_text(render_site(models), encoding="utf-8")
    if ASSETS.is_dir():
        shutil.copytree(ASSETS, SITE_OUT.parent / "assets", dirs_exist_ok=True)
    print(f"Generated {README_OUT.relative_to(ROOT)} and {SITE_OUT.relative_to(ROOT)} ({len(models)} models)")


if __name__ == "__main__":
    main()
