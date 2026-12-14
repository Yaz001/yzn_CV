# Portfolio development

The portfolio website contains professional experience, selected personal work,
case studies and interactive product presentations. Project-specific galleries
are maintained in `projects.html`; the homepage uses brief project cards and
focuses on Yazan’s professional experience. The root README introduces Yazan.

## Source

- `index.html`, `projects.html`: homepage and selected-project directory.
- `style.css`, `script.js`: base styles, project filtering and case-study dialogs.
- `motion.css`, `motion.js`: motion preferences, workflow illustration, expertise explorer and gallery dialogs.
- `cosmic.css`, `cosmic.js`: the space visual identity, decorative star field, scene motion and responsive hero.
- `assets/work/`: personal-project visual assets.
- `downloads/`: the web CV, without employer identity or telephone number. The complete professional CV is maintained separately.
- `demos/`: browser demonstrations with fictional local records.
- `tools/sync_demos.py`: refresh selected public samples from sibling checkouts.

Rawq's presentation source is mirrored from
`Yaz001/Flutter-IOS-Build-Rawq/showcase/`. It is a browser presentation; the
original Flutter app source is not bundled. Wuduh's interface gallery uses
fictional records and does not distribute private application source or
personal financial records.

## Preview

From the repository root:

```sh
python3 tools/serve_preview.py --port 8088
```

Open `http://localhost:8088/`. No package build is required. The preview handler
blocks dotfiles, Git metadata, paths resolving outside the project and directory
listings. Bind to `0.0.0.0` only when an authenticated preview route requires it.

## Publication

Public portfolio publishing remains paused. The Pages workflow uploads only
`private-placeholder/`. The complete portfolio is retained for local review.

## Verification

[Browser test instructions](../tests/README.md) cover project filtering,
case-study and image dialogs, workflow interactions, theme and motion
preferences, reduced motion, and responsive layouts. Public samples are checked
independently of production backend services.
