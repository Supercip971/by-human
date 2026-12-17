from copy import deepcopy
import json
import subprocess

f = json.load(open("ring.json"))

proj_in = open("projects.template.md", "r")
buffer = proj_in.read()
proj_in.close()

f = sorted(f, key=lambda x: x["name"])

for ent in f:
    source = ent["source"]

    if source == None:
        source = ent["link"]

    link = ent["link"]

    if link == None:
        link = ent["source"]

    link_sanitized: str = link
    link_sanitized = link_sanitized.replace("https://", "")
    link_sanitized = link_sanitized.replace("http://", "")
    link_sanitized = link_sanitized.replace("www.", "")
    link_sanitized = link_sanitized.split("/")[0]

    buffer = buffer.replace(
        "<!-- __RING__ -->",
        f'<tr>\n\
              <td><a href="{source}">{ent["name"]}</a></td>\n\
              <td>{ent["description"]}</td>\n\
              <td><a href="{link}">{link_sanitized}</a></td>\n\
              <td>{ent["kind"]}</td>\n\
            </tr>\n\
            <!-- __RING__ -->\n',
    )

proj = open("projects.md", "w")
proj.write(buffer)
proj.close()

subprocess.run(
    [
        "npx",
        "singlemd",
        "--input",
        "./readme.md",
        "--output",
        "index.html",
        "--style",
        "./style.css",
    ]
)
subprocess.run(
    [
        "npx",
        "singlemd",
        "--input",
        "./projects.md",
        "--output",
        "projects.html",
        "--style",
        "./style.css",
    ]
)

# npx singlemd --input ./readme.md --output index.html --style ./style.css
# npx singlemd --input ./projects.md --output projects.html --style ./style.css
