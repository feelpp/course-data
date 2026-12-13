# Local npm artifacts

The course installs `@feelpp/antora-extensions` 1.1.0 from npm for Pagefind.
The lockfile pins the package and the platform-specific Pagefind binaries.
The playbook loads only the Jupyter module of the local
`feelpp-antora-extensions-1.0.0-rc.7-dev.3.tgz` archive through
`@course-data/antora-jupyter`. This preserves exercise metadata and private-cell
checks in student notebooks. Keep the published extension's Jupyter converter
disabled until it passes the same course tests. The AsciiDoc renderer also
uses a local Feel++ archive.

`course-data-braces-3.0.3-course.1.tgz` is a private, locally patched
copy of upstream `braces@3.0.3`, installed under the usual `braces` dependency
name through the root dependency and `$braces` override.

The patch mitigates [GHSA-vfj7-8cjw-p6xm](https://github.com/advisories/GHSA-vfj7-8cjw-p6xm).
At the 5 October 2026 review, npm and the upstream advisory listed no patched
release. It bounds parser nesting to 100 brace/parenthesis blocks and validates
direct AST inputs iteratively before compilation, expansion or stringification.
Parent/previous backlinks are not followed. The hard limit cannot be disabled
through options. Existing expansion limits remain unchanged.

`braces-3.0.3-course.1.patch` contains the complete changes, including the explicit
`@course-data/braces` name and private fork version. The archive retains upstream
source, README and MIT licence. The audit gate has no new advisory exemptions.
Tests cover normal expansion and file discovery, deeply nested and unclosed
patterns, direct ASTs and cycles. Replace the override with a verified compatible
upstream fix when one is available.

To rebuild the archive from upstream, from the repository root:

```sh
mkdir -p build/braces-source
npm pack braces@3.0.3 --pack-destination build/braces-source
tar -xzf build/braces-source/braces-3.0.3.tgz -C build/braces-source
patch -d build/braces-source/package -p1 < vendor/npm/braces-3.0.3-course.1.patch
npm pack ./build/braces-source/package --pack-destination vendor/npm
```

The npm lockfile records the archive's integrity. Use `npm ci`, `npm run audit`
and `npm run check` to verify installation and course compatibility.
