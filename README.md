# Yazan Al Hasani — Portfolio

A personal portfolio focused on .NET development, API integration and mobile experiences.

![Actual portfolio interaction recording](docs/screenshots/portfolio-motion.gif)

[Static homepage preview](docs/screenshots/portfolio-cover.png) · [Mobile preview](docs/screenshots/portfolio-mobile.png)

![Wuduh interface gallery with fictional demonstration records](docs/screenshots/portfolio-interface-gallery.png)

## Experience and personal work

Professional experience is described at an industry level, with no employer or client identities. Five personal projects have dedicated case studies: Commerce, Task Management, Weather, Wuduh and Rawq. Public web samples use clearly labelled demonstration modes; the private mobile project is illustrated with real interface captures containing fictional demonstration records. Its application source and personal records are not embedded.

The interface includes an animated systems illustration with three interactive workflows, an experience explorer, a four-screen mobile gallery with keyboard-accessible previews, scroll reveals, reading progress, project filters and case-study dialogs. Light/dark preference and motion controls persist locally, and reduced-motion settings are respected.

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

Rawq is presented through original product artwork and a responsive Arabic browser showcase with fictional local data. Its presentation source is mirrored from `Yaz001/Flutter-IOS-Build-Rawq/showcase/`; the original Flutter app source is not bundled.
