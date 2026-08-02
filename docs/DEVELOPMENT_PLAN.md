# Development plan

## Phase 1: Repository foundation

- Add project documentation and audit notes.
- Add GitHub issue templates and pull request template.
- Add changelog and security policy.
- Add automated static-site validation in GitHub Actions.
- Apply low-risk HTML hardening and performance hints without changing visual behavior.

## Phase 2: Maintainability refactor

- Extract shared header/footer navigation into reusable templates or a static-site generator.
- Consolidate repeated rollover styles and page CSS.
- Normalize asset names and remove unused files.
- Add formatting/linting tools with documented commands.

## Phase 3: Security and dependency modernization

- Replace jQuery 1.12.4 and old jQuery UI usage with modern, dependency-light JavaScript.
- Add iframe sandboxing and referrer policies after testing embedded registration flows.
- Add Content Security Policy guidance for deployment.

## Phase 4: Responsive and accessibility upgrade

- Replace fixed absolute layouts with responsive CSS.
- Add semantic navigation and landmarks.
- Improve alt text, focus states, keyboard navigation, and color contrast.
- Test on mobile, tablet, and desktop viewports.

## Phase 5: SEO and performance optimization

- Add unique metadata per page, canonical URLs, sitemap, and robots.txt.
- Compress and convert image assets with fallback support.
- Track Core Web Vitals and iterate on render-blocking resources.
