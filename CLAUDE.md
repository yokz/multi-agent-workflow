# Claude Code Workflow

## GitHub Issue Workflow

When given a GitHub issue number, follow these steps:

1. **Fetch the issue** using the GitHub MCP to get the full title, description, and any labels or comments.

2. **Create a new branch** named after the issue type and number:
   - `feature/issue-<number>` for new features or enhancements
   - `fix/issue-<number>` for bug fixes

3. **Understand the requirements** from the issue before writing any code. If anything is ambiguous, ask for clarification first — do not start implementing until the requirements are clear.

4. **Implement the changes** as described in the issue.

5. **Write tests** for the implementation and run them. Iterate until all tests pass.

6. **Commit the changes** with a meaningful commit message that references the issue number, e.g.:
   ```
   Add user authentication flow

   Implements the login and logout endpoints as described in issue #42.
   ```

7. **Push the branch** and **create a PR** that:
   - Links back to the issue using `Closes #<issue-number>` in the description
   - Summarizes what was changed and why

## Rules

- **Never push directly to `main`.**
- **Always ask for clarification** if the issue description is ambiguous before writing any code.
- **PR descriptions** must summarize what was changed and why, not just what files were touched.
