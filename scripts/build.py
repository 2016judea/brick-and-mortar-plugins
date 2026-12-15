#!/usr/bin/env python3
"""Write every generated file in this marketplace from catalog.json.

Generated: .claude-plugin/marketplace.json, README.md, and in each plugins/<name>/:
.claude-plugin/plugin.json, .mcp.json, README.md, LICENSE.
Hand-written (never touched here): plugins/<name>/skills/ and plugins/<name>/commands/.
Edit catalog.json or a command's front matter, then run: python3 scripts/build.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT = json.loads((ROOT / "catalog.json").read_text())
MP = CAT["marketplace"]
REPO = "2016judea/brick-and-mortar-plugins"
VERSION = "1.0.0"

LICENSE = """Copyright (c) 2026 Brick and Mortar AI LLC. All rights reserved.

These files are published so the {title} plugin can be installed and used with Claude. No other
permission is granted to copy, modify or redistribute them, in whole or in part, without written
permission from the copyright holder.
"""


def front_matter(path):
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip().strip('"')
    return out


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def support_line(p):
    s = p["support"]
    return f"email {s[7:]}" if s.startswith("mailto:") else f"[{s.split('//')[1]}]({s})"


def plugin_readme(p, d):
    cmds = sorted((d / "commands").glob("*.md"))
    skills = sorted((d / "skills").glob("*/SKILL.md"))
    lines = [f"# {p['title']} plugin for Claude", "", f"**Live:** {p['site']}", "", p["short"], "", p["about"], ""]
    lines += ["## Commands", ""]
    for c in cmds:
        fm = front_matter(c)
        hint = f" {fm['argument-hint']}" if fm.get("argument-hint") else ""
        lines.append(f"- `/{p['name']}:{c.stem}{hint}`: {fm.get('description', '')}")
    lines += ["", "## Skills", ""]
    for s in skills:
        fm = front_matter(s)
        lines.append(f"- `{fm.get('name', s.parent.name)}`: {fm.get('description', '').split('. Use when')[0]}.")
    lines += [
        "",
        "## Install",
        "",
        "In Claude (web, desktop or mobile): Customize > Plugins, then find it in the directory once it is listed.",
        "",
        "In Claude Code:",
        "",
        "```",
        f"claude plugin marketplace add {REPO}",
        f"claude plugin install {p['name']}@{MP['name']}",
        "```",
        "",
        f"The plugin connects to the {p['title']} connector at `{p['url']}`. It holds no server code and no data:",
        "the skills only say how to use the connector's tools well.",
        "",
        "## Support and privacy",
        "",
        f"Help: {support_line(p)}. Privacy: [{p['privacy'].split('//')[1]}]({p['privacy']}).",
        "",
        f"{p['independent']} Made by Brick and Mortar AI LLC.",
        "",
    ]
    return "\n".join(lines)


def main():
    entries = []
    for p in CAT["plugins"]:
        d = ROOT / "plugins" / p["name"]
        manifest = {
            "name": p["name"],
            "displayName": p["title"],
            "version": p.get("version", VERSION),
            "description": p.get("description", p["short"]),
            "author": {"name": MP["owner"], "email": MP["email"]},
            "homepage": p["site"],
            "license": "LicenseRef-All-Rights-Reserved",
            "keywords": p["keywords"],
            "privacyPolicyUrl": p["privacy"],
            "repository": "https://github.com/2016judea/brick-and-mortar-plugins",
        }
        if p["support"].startswith("http"):
            manifest["supportUrl"] = p["support"]
        if p.get("docs"):
            manifest["documentationUrl"] = p["docs"]
        if p.get("terms"):
            manifest["termsOfServiceUrl"] = p["terms"]
        write(d / ".claude-plugin" / "plugin.json", json.dumps(manifest, indent=2) + "\n")
        mcp = {"mcpServers": {p["name"]: {"type": "http", "url": p["url"]}}}
        write(d / ".mcp.json", json.dumps(mcp, indent=2) + "\n")
        write(d / "LICENSE", LICENSE.format(title=p["title"]))
        write(d / "README.md", plugin_readme(p, d))
        entries.append({
            "name": p["name"],
            "description": p.get("description", p["short"]),
            "version": p.get("version", VERSION),
            "source": f"./plugins/{p['name']}",
            "category": "productivity",
            "homepage": p["site"],
        })
    for e in CAT["external"]:
        entries.append({"name": e["name"], "description": e["description"],
                        "source": {"source": "github", "repo": e["repo"]}})
    market = {
        "name": MP["name"],
        "owner": {"name": MP["owner"], "email": MP["email"]},
        "metadata": {"description": MP["description"], "version": VERSION},
        "plugins": entries,
    }
    write(ROOT / ".claude-plugin" / "marketplace.json", json.dumps(market, indent=2) + "\n")

    rows = [f"| [{p['title']}](plugins/{p['name']}) | {p['short']} | `{p['name']}@{MP['name']}` |" for p in CAT["plugins"]]
    rows += [f"| [Fair Line](https://github.com/{e['repo']}) | {e['description']} | `{e['name']}@{MP['name']}` |" for e in CAT["external"]]
    readme = "\n".join([
        "# Brick & Mortar plugins for Claude",
        "",
        "**Live:** https://brickandmortar.dev",
        "",
        "Each plugin pairs one Brick & Mortar connector with skills and commands that tell Claude how to use it well:",
        "the order the tools go in, what a good answer looks like, and what to show the person. The connectors do",
        "the work on our servers. This repository holds only the instructions, never server code or data.",
        "",
        "## Install in Claude Code",
        "",
        "```",
        f"claude plugin marketplace add {REPO}",
        f"claude plugin install <plugin>@{MP['name']}",
        "```",
        "",
        "In Claude (web, desktop or mobile), each plugin is listed in the directory under Customize > Plugins.",
        "",
        "| Plugin | What it does | Install name |",
        "|---|---|---|",
        *rows,
        "",
        "Help: aidan@brickandmortar.dev, or each product's own support page linked from its plugin README.",
        "",
        "Copyright Brick and Mortar AI LLC. All rights reserved; see LICENSE.",
        "",
    ])
    write(ROOT / "README.md", readme)
    write(ROOT / "LICENSE", LICENSE.format(title="Brick & Mortar"))
    print(f"built {len(CAT['plugins'])} plugins + {len(CAT['external'])} external entries")


if __name__ == "__main__":
    main()
