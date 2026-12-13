# Antora UI bundle

The course uses [feelpp/antora-ui v0.57.0](https://github.com/feelpp/antora-ui/releases/tag/v0.57.0).
The release archive `ui-bundle-v0.57.0.zip` was downloaded on 2026-12-13 from the [v0.57.0 release](https://github.com/feelpp/antora-ui/releases/download/v0.57.0/ui-bundle.zip).
Its SHA-256 is `342909d01781a86eefbccc2e034a11d24c91e052c89fee5173514dba7844c29b`.
Keeping a verified copy here lets the same course revision build offline even after the next UI release.

## Search

During `npm run site`, [@feelpp/antora-extensions 1.1.0](https://www.npmjs.com/package/@feelpp/antora-extensions/v/1.1.0) builds the Pagefind index in `public/pagefind/`.
The shared UI loads the search engine and the relevant index fragments on demand.
The course's `head-meta.hbs` marks solution pages with `noindex` before indexing.
`npm run site:check` checks the generated assets and compares indexed URLs with the course pages.

For a quick check, search for `trees` from a nested page and open the decision trees lesson.
The local URL starts with `/course-data/sessions/`.
On GitHub Pages the project and component are both called `course-data`, so the lesson URL starts with `/course-data/course-data/sessions/`.
The browser should load search assets under `/pagefind/` locally or `/course-data/pagefind/` on Pages.

## Updating the bundle

1. Run `gh release view -R feelpp/antora-ui --json tagName,assets` to identify the latest stable version and archive digest.
2. Run `gh release download <tag> -R feelpp/antora-ui --pattern ui-bundle.zip` in a temporary directory with the tag from the previous step. Verify the SHA-256 against the release before replacing the versioned ZIP.
3. Update `site.yml`, `curriculum.yml`, the checksum in `tools/validate_repository.py`, the release inputs in `tools/qualify_release.py` and the bundle record here.
4. Run `npm run check` and repeat the search check at both mount points. Follow the [course release checks](../../docs/governance/release-qualification.md) in a clean checkout.
