# Security Policy

This document outlines security procedures and general policies.

* [Supported Versions](#supported-versions)
* [Reporting a Vulnerability](#reporting-a-vulnerability)
* [Disclosure Policy](#disclosure-policy)
* [Comments](#comments)

## Supported Versions

Security fixes target the latest release. Before the first release, they target the default branch. Maintainers assess backports to older versions case by case.

## Reporting a Vulnerability

Email [git@kyaulabs.com](mailto:git@kyaulabs.com) privately. Do not open a public issue. Include the affected version or commit, steps to reproduce the problem, and its impact. Omit credentials and other sensitive data.

The lead maintainer will acknowledge your email within 48 hours, and will send a more detailed response within 48 hours indicating the next steps in handling your report. After the initial reply to your report, the security team will endeavor to keep you informed of the progress towards a fix and full announcement, and may ask for additional information or guidance.

Report security bugs in third-party modules/packages to the person or team maintaining the module and/or package.

## Disclosure Policy

When the security team receives a security bug report, they will assign it to a primary handler. This person will coordinate the fix and release process, involving the following steps:

* Confirm the problem and determine the affected versions.
* Audit code to find any potential similar problems.
* Prepare fixes for all releases still under maintenance. These fixes will be released as fast as possible.

## Comments

If you have suggestions on how this process could be improved please submit a pull request.
