# Project Backlog

Track epics and user stories here. Keep project-wide decisions and documentation in `docs/project/`.

## Create an entry

- Use `<id>-<kebab-case-slug>/README.md` for epics and for stories within an epic. Use a decimal ID
  padded to at least three digits. Epics and stories share one ID sequence across the whole repo,
  including both levels of archive. Allocate the next number after the highest ID; never reuse or
  renumber existing IDs. Preserve canceled entries in the archive, too. Check for duplicates after
  merging parallel additions; resolve a new collision before work begins.
- Put the goal and scope in the epic README. Put the user story, acceptance criteria, and the
  matching OpenSpec change name (when enabled) in the story README.

```text
docs/backlog/
  README.md
  001-manage-users/
    README.md
    002-create-users/README.md
    archive/
  archive/
```

## Work on and close a story

1. When OpenSpec is configured, propose the story as an OpenSpec change before implementation.
   Use the story directory name as the change name for new changes; record the link in the story.
   Keep the implementation plan, specs, and tasks in OpenSpec. Without OpenSpec, follow the
   story's acceptance criteria directly.
2. When implementation and verification are complete and the story is being closed, archive the
   linked OpenSpec change using its normal validation and archive workflow. If it fails or is still
   incomplete, leave the story active. If it is already archived, use the existing archive location.
3. Move the story into its epic's `archive/` with the same directory name. After all stories in an
   epic are closed, move the whole epic into `docs/backlog/archive/`. Update links to moved files;
   do not overwrite a destination or discard history.
