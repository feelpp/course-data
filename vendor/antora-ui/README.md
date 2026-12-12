# Antora UI pin

The course site uses `feelpp/antora-ui` v0.53.

- Release: https://github.com/feelpp/antora-ui/releases/tag/v0.53
- Bundle: `ui-bundle-v0.53.zip`
- SHA-256: `d453b23caec62bfb33c05f2a661a2bf7303f996537ac206de95f176d9db9cd15`
- Retrieved: 2026-07-18

The playbook references this vendored bundle instead of a moving `latest` URL. Upgrades require a reviewed release, checksum update, clean site build, and visual smoke test.

## Search compatibility

The course keeps the reviewed v0.53 archive intact. Antora overlays `docs/course/supplemental-ui/js/site.js` from the shared `feelpp/antora-ui` build. Only the search module differs from the JavaScript in the archive. The course stylesheet also carries the shared search link colour for contrast.

- Shared source is `src/js/07-search.js` in `feelpp/antora-ui` (v0.55.0 plus the search fix). Its SHA-256 is `6c645e2d3b347993624095778f6c970afff191ae5ed8bf7f5deaeeb015c7aac8`.
- The generated `js/site.js` has SHA-256 `3c72e68b3bff216ebdb02812f2c7484884aa486576d3a89b95e84e2aec1ab3e1`. Rebuild it with `npm ci` and `npm run build:ui` in the UI repository, then extract the file from `build/ui-bundle.zip`. Edit the shared source for future fixes.

The pinned extension already writes `search-index.json` during the Antora build. Its paths start at the output directory. In production the project path and component name are both `course-data`, so a lesson at `/course-data/sessions/trees-and-forests.html` in local preview has the public path `/course-data/course-data/sessions/trees-and-forests.html`. The client resolves both paths from the current page.

When upgrading to a reviewed UI release that includes the fix, remove the JavaScript overlay, the search-specific colour override and the supplemental script checksum entries. Verify a search from a nested page on both the preview server and the project path before publishing.

