# Documents and office files

Docs, Word, Excel, PowerPoint, PDF and Google Workspace files.

Back to the [catalog](../README.md).

## Plugins

| Plugin                    | Skills | Agents | Commands |
| ------------------------- | ------ | ------ | -------- |
| [pdf-viewer](#pdf-viewer) | 1      | 0      | 4        |

### pdf-viewer

View, annotate, and sign PDFs in a live interactive viewer. Mark up contracts, fill forms with visual
feedback, stamp approvals, and place signatures — then download the annotated copy.

v0.2.0 · Anthropic · installed from: Plugin directory

Skills (1):

- `pdf-viewer:view-pdf`: Interactive PDF viewer. Use when the user wants to open, show, or view a PDF and
  collaborate on it visually — annotate, highlight, stamp, fill form fields, place…

Commands (4):

- `/annotate`: Collaboratively annotate a PDF — propose markup, review together, iterate
- `/fill-form`: Fill PDF form fields interactively with live visual feedback
- `/open`: Open a PDF in the interactive viewer
- `/sign`: Place a signature or initials image on a PDF

MCP servers: `pdf`

## Built-in skills

Skills that ship with Claude itself, not with a plugin.

- `doc-coauthoring`: Guide users through a structured workflow for co-authoring documentation.
- `docs`: docs (editable docs people share and comment on; the default for any document, named as a doc or
  not: a document, report, proposal, resume, cover letter, letter…
- `docx`: Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx)
  or Word templates (.dotx).
- `file-reading`: Router for uploaded files whose content is not in context: picks the right tool per file
  type (pdf, docx, xlsx, csv, json, images, archives, ebooks).
- `google-workspace`: Read this before the first Google Drive, Docs, Sheets or Slides connector call
  whenever the task creates or changes a Google file.
- `pdf`: Use this skill whenever the user wants to do anything with PDF files.
- `pdf-reading`: Read, inspect and extract content from PDF files: text, page images, tables, forms and
  embedded attachments.
- `pptx`: Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both.
- `xlsx`: Use this skill any time a spreadsheet file is the primary input or output.
