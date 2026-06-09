---
name: github-repo-management
title: GitHub Repository Management
description: Manages GitHub repositories, including cloning, creation, forking, remotes, and releases.
tags: [github, git, devops, repository]
---

# GitHub Repository Management

This skill provides functionality for managing GitHub repositories.

## Triggers
- User mentions cloning, creating, forking, or managing remote repositories.
- User requests actions related to GitHub repository lifecycles.

## Actions
- **Clone Repository:** Clone repositories from GitHub.
- **Create Repository:** Create new repositories on GitHub.
- **Fork Repository:** Fork existing repositories.
- **Manage Remotes:** Add, remove, or configure Git remotes.
- **Manage Releases:** Create, edit, or manage repository releases.

## Pitfalls and Troubleshooting
- **Cloning Issues - Empty Repositories (Only .git/ files):** When cloning repositories using `gh repo clone` and the resulting directory *only* contains Git's internal `.git/` files (despite the clone command reporting success), it indicates that the repository's actual content was not retrieved. This can happen due to:
    - **Shallow Clone Limitations:** A shallow clone (`--depth 1`) might fail to retrieve all necessary content in certain repositories. If only `.git/` files are found, try performing a **full clone** by omitting the `--depth 1` flag (e.g., `gh repo clone <repo_name> --`).
    - **Command Flag Errors:** Ensure Git flags are correctly passed using `--` and that only standard Git flags are used (e.g., `--depth 1` is valid, but flags like `-n` might cause issues or be misinterpreted). Incorrect flags can lead to incomplete clones.
    - **Existing Local Directory:** If a directory with the same name already exists, it can prevent cloning. Remove the existing directory (`rm -rf <directory_path>`) before retrying the clone.

## Examples
- Clone a repository (full clone): `gh repo clone owner/repo --`
- Clone a repository (shallow clone, if full clone is too large): `gh repo clone owner/repo -- --depth 1` (Note: If content is missing, try a full clone first.)
- Create a new repository: `gh repo create my-new-repo --public`
