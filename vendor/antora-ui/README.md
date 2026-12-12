# Antora UI bundle

The course uses [feelpp/antora-ui v0.56.0](https://github.com/feelpp/antora-ui/releases/tag/v0.56.0).
The release archive `ui-bundle-v0.56.0.zip` was downloaded on 2026-12-12 from the [latest stable bundle](https://github.com/feelpp/antora-ui/releases/latest/download/ui-bundle.zip).
Its SHA-256 is `74e2564a13fdfdaec20a634906432cdb8b7932460ed4f22c4effcf38e0a9f83f`.
Keeping a verified copy here lets the same course revision build offline even after the next UI release.

## Search

The Feel++ Antora extension generates `search-index.json` in the output directory during the normal site build.
The shared UI resolves the index and its links relative to the site root.
The course uses the bundle's own JavaScript, stylesheet and footer scripts.

For a quick check, search for `trees` from a nested page and open the decision trees lesson.
The local URL starts with `/course-data/sessions/`.
On GitHub Pages the project and component are both called `course-data`, so the lesson URL starts with `/course-data/course-data/sessions/`.
The browser should request a single index at `/search-index.json` locally or `/course-data/search-index.json` on Pages.

## Updating the bundle

1. Run `gh release view -R feelpp/antora-ui --json tagName,assets` to identify the latest stable version and archive digest.
2. Run `gh release download -R feelpp/antora-ui --pattern ui-bundle.zip` in a temporary directory. Verify the SHA-256 against the release before replacing the versioned ZIP.
3. Update `site.yml`, `curriculum.yml`, the checksum in `tools/validate_repository.py`, the release inputs in `tools/qualify_release.py` and the bundle record here.
4. Run `npm run check` and repeat the search check at both mount points. Follow the [course release checks](../../docs/governance/release-qualification.md) in a clean checkout.
