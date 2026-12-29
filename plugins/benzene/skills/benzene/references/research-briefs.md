# Research briefs: one subagent per office

Launch one per office the interview's roster kept (step 2; six for a full roster; the research is step 3), in parallel, with the
purpose, the competitor list and that office's section of `.benzene/interview.md` filled in. Each writes
`.benzene/standards/<office>.md` in the structure given; the merged `benzene-standards.yaml` is written from
the reports afterwards. The rules every brief carries:

- No shortcuts: every number comes from a page the subagent actually fetched, with its URL and the
  date; anything it could not verify goes under **Unverified**, never into a bar.
- Prefer competitors with a company or a sustained team behind them: they show all six offices.
- "The bar for our product" is a numbered list of **measurable** standards, each with a target, the
  competitors that set it, and how a small script could verify it on a repository.
- "Channels" names where the competitors publish that kind of material, with URLs.
- The CEO's answers bound the research: the audience is the CEO's audience (the competitors are those who
  serve it), an account the CEO does not own is not a channel, a price or a decision the CEO gave is a fact
  and the competitors' values its context. Say where the competition does otherwise; never overrule the CEO.

Replace `<purpose>` and `<competitors>` below, and append the office's section of `.benzene/interview.md` to
its brief under the line `The CEO answered:`. Suggested competitor lists sit at the end.

## CTO: the technical standard

> You are the CTO research scout for a new product whose purpose is: `<purpose>`. Study the TECHNICAL
> standard the competition sets with real evidence from the web, and write one report file,
> `.benzene/standards/cto.md`. Competitors: `<competitors>` (cover at least six).
> Measure for each: size of the core artefact (bytes, minified and gzipped), build tooling, browser or
> platform support policy, accessibility stance, customisation mechanism, test suite and CI, release
> cadence (last five release dates), semver, docs tooling, distribution (npm, CDN), stars and open
> issues, licence, and HOW THE PRODUCT SHOWS ITSELF: the docs site or demo generated from the repository,
> whether it is built with the product itself, the playground, the kitchen-sink or examples page. MEASURE the
> best docs site with a browser (Playwright): the nav (position, height, what it lists), the hero (name, tagline,
> size claim, version, call to action), the order of elements in one component section (title, description,
> live example, code block), container width, spacing, body font and size, the footer, and whether a 375 px
> viewport scrolls horizontally. These numbers become the UI bar of the showcase, owned by a skill of the CTO.
> Structure: `# CTO: the technical standard the competition sets` / `## Competitors` (name, behind it,
> since, what it is, source) / `## Evidence` (competitor, aspect, value, how measured, source URL,
> fetched) / `## The bar for our product` / `## Channels` / `## Unverified`.

## COO: how the organisation is run

> You are the COO research scout for `<purpose>`. Study the MANAGEMENT AND OPERATIONS standard the
> competition sets and write `.benzene/standards/coo.md`. Competitors: `<competitors>`.
> Document: team size and roles, governance, roadmap practice, release process and notes, contribution
> process (CONTRIBUTING, templates, triage labels, response times), support model, how they plan work
> across product, docs and marketing, and the order in which they shipped things in their first two
> years (framework, docs, blog, community channel, paid product, hires) with dates.
> Structure: `# COO: ...` / `## Competitors` / `## Evidence` / `## The sequence` / `## The bar for our
> product` / `## Channels` / `## Unverified`.

## CIO: how they got seeded

> You are the CIO research scout for `<purpose>`. Study how the competition got FUNDED AND SEEDED, the
> pitches they made, the leverage they had, the market necessities they satisfied, and write
> `.benzene/standards/cio.md`. Cases: `<competitors>`, plus GitHub Sponsors, Open Collective, Kickstarter,
> Patreon or VC pages for any of them.
> Document per case: the pitch (problem, for whom, why now), the ask (amount, tiers, what backers got),
> the outcome (raised, backers, time), the leverage before asking (audience, prior product, stars),
> the necessity satisfied, the timing relative to launch.
> Structure: `# CIO: how the competition got seeded` / `## Cases` / `## Evidence` / `## Pitch anatomy`
> / `## Market necessities satisfied` / `## The bar for our product` / `## Channels` / `## Unverified`.

## CFO: how they earn and grow

> You are the CFO research scout for `<purpose>`. Study the FINANCIAL standard: how the competition
> earns and grows. Write `.benzene/standards/cfo.md`. Cases: `<competitors>`.
> Document: pricing (products, tiers, prices, licence unit), disclosed revenue with the exact quote and
> date, cost signals (team size, collective expenses), growth signals (weekly downloads, stars, sponsor
> counts, with dates), the free-to-paid mechanism, unit economics where stated, marketplace fees.
> Structure: `# CFO: how the competition earns and grows` / `## Cases` / `## Evidence` / `## Pricing
> table` / `## Growth curves` / `## The bar for our product` / `## Channels` / `## Unverified`.

## CXO: how they listen

> You are the CXO research scout for `<purpose>`. Study the FEEDBACK AND ECOSYSTEM standard: how the
> competition listens, what users say, how the ecosystem grows. Write `.benzene/standards/cxo.md`.
> Competitors: `<competitors>`.
> Document: feedback channels with sizes (issues, discussions, Discord, Reddit, Stack Overflow, surveys
> such as State of CSS with usage, satisfaction, retention per year), what users praise and complain
> about (quoted, with URLs), the ecosystem (plugins, themes, playgrounds, integrations), onboarding
> (time to first result), docs quality signals, how the project visibly answered feedback.
> Also propose the AUDIENCE THRESHOLD at which user feedback should start to steer the product, justified
> from the competitors' early history.
> Structure: `# CXO: ...` / `## Competitors` / `## Evidence` / `## What users say` / `## Ecosystem map`
> / `## The bar for our product` (ending with the audience threshold) / `## Channels` / `## Unverified`.

## CMO: how they market

> You are the CMO research scout for `<purpose>`. Study the MARKETING standard across social media and
> other channels, and write `.benzene/standards/cmo.md`. Competitors: `<competitors>`. Many networks block
> scraping: use public pages, press, YouTube and podcast pages, newsletters, the projects' own sites
> and blogs, and say which networks you could not read directly.
> Document: launch stories (where, thread URLs, reception numbers), channels with follower and
> subscriber counts where visible, content formats, the SHOWCASE every campaign points at (the docs
> site, the playground, the demo video, the gallery) and how it is used as an asset, messaging and the
> size or value claim on the home page, the release-announcement playbook, SEO signals, partnerships, paid marketing, campaigns with
> stated success criteria. Include a posting cadence per channel for the first twelve weeks and a
> budget guidance from what the competitors did.
> Structure: `# CMO: the marketing standard the competition sets` / `## Competitors` / `## Evidence` /
> `## Launch stories` / `## Playbooks` / `## The bar for our product` / `## Channels` (which ones an
> API or CLI can post to, with access requirements and cost) / `## Unverified`.

## Suggested competitor lists

- **lightweight CSS framework**: Tailwind CSS (Tailwind Labs), Bootstrap, Bulma, Pico CSS, Pure.css, Milligram, Tachyons, Open Props, UnoCSS, Spectre.css, Water.css, MVP.css, Shoelace / Web Awesome (Font Awesome), Foundation (Zurb).
- **component library**: shadcn/ui, Radix, Chakra UI, Mantine, MUI, Ant Design, Headless UI, daisyUI, HeroUI, Park UI.
- **CLI tool**: oclif, Commander, Click, Typer, Cobra, Ink, clap, the GitHub CLI, Vercel CLI.
- **a business's weekly newsletter** (something to run: the competitors are newsletters, the CTO report adds the platforms): Morning Brew, The Hustle, TLDR, Lenny's Newsletter, The Pragmatic Engineer, Milk Road, Stratechery, JavaScript Weekly; platforms for the CTO: beehiiv, Substack, Kit, Buttondown, Ghost, MailerLite, Mailchimp.
- **documentation site / training**: Docusaurus, MkDocs Material, Starlight, GitBook, Mintlify, Read the Docs, Egghead, Frontend Masters.
