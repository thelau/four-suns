# Open questions as part of the experience (design, 22 Nov 2026)

Laurent's direction: the open questions (about 260, per civilisation, answerable only by community members, speakers or
specialists) should live inside the site as part of the experience, so that reading becomes interactive. Status: design,
not built. Hosting is still undecided, so the first version needs no server.

## Principles
- A question is shown where it matters, with the project's **working answer** and why it is provisional. It is an
  invitation, never a gap announced for its own sake.
- One question at a time, with context: the page, the picture or the sentence it affects.
- Community answers take precedence over the project's own reading (existing rule, OPEN-QUESTIONS.md). Some things stay
  unshown whatever the answer (NOTICE.md cultural protocol).
- **Haudenosaunee: sensitivity first.** Public moments only; questions are put to an adviser, never offered as open
  prompts to any reader. The Longhouse pages show the working answer and a contact line, no answer buttons, until an
  adviser has set the terms.
- No tracking and no accounts. Answers arrive by routes the project already uses.

## Three places in the site
1. **In context.** On a section, plate or panel page, a quiet note "Help us get this right": the question, the working
   answer, a button "I can answer this". The note appears only where `content/open_questions/<w>.md` links the question to
   that page (the files already carry numbers and the pages they affect; the API already serves
   `/worlds/{world}/open_questions.json`).
2. **A page per civilisation: "Open questions".** Filter by topic (names and words, ceremony, language, history,
   what may be shown) and by status (open, answered, in review). A "next question" button walks them one at a time, the
   hardest-to-guess first.
3. **Answered questions stay visible** with the credit the contributor chose, the date, and what changed in the text
   ("Answered by ... on ...; the caption now reads ..."). This turns the list into a visible record of the work.

## How an answer arrives (no server)
- Button "I can answer this" opens a **prefilled GitHub issue** (repo thelau/four-suns) quoting the question number, or a
  prefilled email to the contact address in OPEN-QUESTIONS.md. Template fields: who you are as far as you are
  comfortable, your answer, may we credit you, and whether anything must not be shown.
- Later, once hosting exists, the same button can post to a small form endpoint. The data model does not change.

## Data and build
- Source stays `content/open_questions/<w>.md`. The exporter adds, per question: id, civilisation, topic tags, the
  pages it affects, status, working answer, and (when answered) the answer summary and credit. Statuses are edited by
  hand, like other `edited: true` content.
- The site builds the page per civilisation and the in-context notes from that data; the API and the MCP server expose
  the same fields so bots can ask "what is still open about X".
- `npm run check` validates that every question id referenced by a page exists and that every Haudenosaunee question has
  `adviser_only: true`.

## Build order (when Laurent says go)
1. Add topic and page links to the question files (the experts tag them; about 260 items).
2. Per-civilisation page with filters and "next question".
3. In-context notes on section, plate and panel pages.
4. Prefilled issue and email buttons; the "answered" record.
5. Form endpoint after hosting is decided.
