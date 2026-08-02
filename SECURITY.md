# Security Policy

## Supported versions

This static website is maintained from the default branch. Security fixes should target the latest active branch unless maintainers announce otherwise.

## Reporting a vulnerability

Please do not disclose vulnerabilities publicly before maintainers have had time to investigate.

To report a vulnerability, open a private security advisory in GitHub if available, or contact the repository maintainers directly with:

- Affected page or asset
- Steps to reproduce
- Potential impact
- Suggested remediation, if known

## Security baseline

- Avoid introducing third-party scripts unless they are necessary and reviewed.
- Prefer local, pinned assets for static dependencies.
- Use `rel="noopener noreferrer"` for links that open in a new tab.
- Review embedded third-party iframes for privacy, sandboxing, and referrer-policy options before production deployment.
