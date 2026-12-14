# Yazan Al Hasani — Portfolio

A personal portfolio focused on .NET development, API integration and mobile experiences.

![Portfolio homepage](docs/screenshots/portfolio-cover.png)

## Experience and personal work

Professional experience is described at an industry level, with no employer or client identities. Four personal projects have dedicated case studies: Commerce, Task Management, Weather and Wuduh. Public web samples use clearly labelled demonstration modes; the private mobile project has no embedded source or private application captures.

The interface includes project filters, accessible case-study dialogs, an interactive delivery process, a persistent light/dark theme, keyboard focus and reduced-motion support.

## Source

- `index.html`, `projects.html`: homepage and project directory.
- `style.css`, `script.js`: responsive styling and interactions.
- `assets/work/`: real captures of the public personal applications.
- `downloads/`: web profile without employer identity or telephone number. The complete professional CV is maintained separately.
- `demos/`: public frontend copies with source hashes.
- `tools/sync_demos.py`: refresh samples from sibling public checkouts.

## Preview locally

```sh
python3 -m http.server 8088
```

Open `http://localhost:8088/`. No package build is required.

## Publishing status

Public portfolio publishing is paused. The GitHub Pages workflow uploads only `private-placeholder/`, which displays an unavailable page. The portfolio source is retained here for review and local preview.

## Checks

Browser checks exercise filtering, case-study dialogs, image loading, theme persistence and 360/390/768/1440px layouts. Public demos are tested independently of production backends. [Test instructions](tests/README.md)

## Contact

[yazanalhasani998@gmail.com](mailto:yazanalhasani998@gmail.com) · [GitHub](https://github.com/Yaz001)
