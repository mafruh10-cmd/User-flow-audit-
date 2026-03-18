# UX Rules Master Reference
*Compiled from 16 source files. Actionable rules only — no prose, no examples.*

---

## 1. Navigation & Flow

**Primary nav links must be visible in the header on desktop; use the hamburger only for secondary items.**
Source: UX Rules Batch 4

**Left-align the logo in the top-left corner of every header. Never top-right.**
Source: UX Rules Batch 4

**Keep the header to one row of navigation. Never stack two nav bars on the same page.**
Source: UX Rules Batch 4

**Match the header content width to the page's content container so the two grids align.**
Source: UX Rules Batch 4

**Do not overload the header. Include only logo, primary nav links, and one CTA.**
Source: UX Rules Batch 4

**Use breadcrumbs or a location indicator so users always know their position in the hierarchy.**
Source: UX Rules Batch 4

**Place Settings as a top-level navigation item, never inside a "More" overflow menu.**
Source: UX Rules Batch 4

**Use cascading submenus for deep structures; never require users to click through multiple pages to reach subcategories.**
Source: UX Rules Batch 4

**Group menu items with thin, low-contrast dividers; separate unrelated action clusters visually.**
Source: UX Rules Batch 4

**Keep all critical menu options fully visible; use a "More" affordance for overflow rather than clipping.**
Source: UX Rules Batch 4

**Always pair navigation icons with short text labels.**
Source: UX Rules Batch 4 / UI Tips

**Place Help & Feedback options at the bottom of navigation, with Sign Out last.**
Source: UX Rules Batch 1

**In multi-step flows, label every step explicitly and make completed steps clickable/navigable.**
Source: UI Tips

**In left-to-right cultures, place the primary/confirm action on the right of dialog button pairs.**
Source: UI Tips

**Use progressive disclosure to hide advanced options; show only essential fields by default.**
Source: UX Rules Batch 1 / Psydesign

**Avoid placing users in flows they cannot exit; always provide a visible Back or Cancel option.**
Source: UX Rules Batch 1

**Allow users to swap, edit, or modify directional inputs (e.g., origin/destination) without starting over.**
Source: UX Rules Batch 1

**The most used 20% of features drive 80% of usage — identify and optimize those paths first.**
Source: Psydesign (Pareto Principle)

**Never auto-submit or redirect on focus change; context changes must only happen when the user requests them.**
Source: WCAG 2.2 (3.2.1, 3.2.5)

**Tab order must follow the natural reading and interaction flow of the page.**
Source: WCAG 2.2 (2.4.3) / UX Rules Batch 1

---

## 2. Cognitive Load & Clarity

**Every question a page raises — "Where am I?", "What's most important?" — adds cognitive load. Remove it.**
Source: Don't Make Me Think (Krug)

**Design for System 1 (fast, pattern-matching) thinking. The right action must be obvious without conscious effort.**
Source: 100 More Things (Weinschenk)

**Reduce the number of choices at every decision point. More options leads to harder decisions (Hick's Law).**
Source: Psydesign

**Working memory holds 7±2 items. Navigation menus, option groups, and form sections should not exceed 7 items.**
Source: Psydesign (Miller's Law)

**Complexity cannot be eliminated, only moved. Simplifying the UI moves complexity to user behaviour.**
Source: Psydesign (Tesler's Law)

**Never front-load complexity. Reveal advanced options only when needed.**
Source: Psydesign (Progressive Disclosure)

**Use consistent terminology and iconography throughout — repetition builds muscle memory and reduces load.**
Source: 100 More Things

**Keep alert and dialog copy trimmed to the essential question or message only.**
Source: UX Rules Batch 1

**Replace cursor/wait cursors and blank screens with skeleton screens or progress indicators.**
Source: UI Tips

**Defaults are extremely sticky — set defaults to the optimal choice for the majority of users.**
Source: Psydesign (Default Bias)

**Place the highest-stakes decision early in a flow, before the user is fatigued by prior choices.**
Source: Psydesign (Decision Fatigue)

**Showing "what the system is doing" during wait states increases perceived value and reduces frustration.**
Source: Psydesign (Labor Illusion)

**Group related information into chunks — sections, cards, visual groups. Chunked information is easier to remember.**
Source: Psydesign (Chunking)

**Matched conventions reduce friction. Use established patterns users already know from other products.**
Source: Psydesign (Expectations Bias / Familiarity Bias)

**Don't ask users to re-enter information already provided in the same session.**
Source: WCAG 2.2 (3.3.7)

---

## 3. Visual Hierarchy & Layout

**The visual weight of elements must match their information hierarchy. Critical info gets highest visual weight.**
Source: Psydesign (Visual Hierarchy)

**Use visual salience deliberately: the primary CTA must be the most visually prominent element on the page.**
Source: 100 More Things / Psydesign (Von Restorff Effect)

**Use visual differentiation — color, size, shape — to make the single most important element stand out. Equally important elements disappear equally.**
Source: Psydesign (Von Restorff Effect)

**The highest-contrast element receives the most attention. Suppress contrast for secondary content.**
Source: Psydesign (Contrast)

**Place the most important items first and last in any list; middle positions have the lowest recall.**
Source: Psydesign (Serial Position Effect)

**Elements close together are perceived as related; elements with larger gaps are perceived as separate.**
Source: Psydesign (Law of Proximity) / UI Tips (Gestalt)

**Elements that share color, shape, or size are perceived as belonging to the same group or function.**
Source: Psydesign (Law of Similarity)

**Use a modular type scale with meaningful size jumps (not similar increments) to establish clear hierarchy.**
Source: UX Rules Batch 5

**Apply different button styles (filled vs. ghost/text) to distinguish primary from secondary actions.**
Source: UX Rules Batch 3

**Never make the most dangerous action (Delete, Deactivate) visually prominent.**
Source: 100 More Things / Psydesign (Fitts's Law)

**Hero sections must pass the 5-second rule: users should grasp the product's core value within 5 seconds.**
Source: UX Rules Batch 3

**Hero headlines must communicate the value proposition clearly when read in isolation.**
Source: UX Rules Batch 3

**Add a directional cue (arrow, animation) to guide users toward the next section when content continues below the fold.**
Source: UX Rules Batch 3

**In tables, left-align text and right-align numbers. Centered cells create a ragged, hard-to-scan layout.**
Source: UI Tips

**Emphasize the data in tables, not the labels — de-emphasize labels with smaller, lighter text.**
Source: UI Tips

**Use a single navigation header per page. Consolidate secondary navigation into tabs or a sidebar.**
Source: UX Rules Batch 4

**Keep modal dialogs centered both horizontally and vertically on screen.**
Source: UX Rules Batch 4

**Always apply a semi-transparent dark overlay behind modals to focus user attention on the dialog.**
Source: UX Rules Batch 4

**In dark mode, elements that sit on top (cards, modals) must be lighter than the background.**
Source: UI Tips

---

## 4. Affordance & Interaction

**Make clickable things look unambiguously clickable. Eliminate the gray zone between "clickable" and "not clickable".**
Source: Don't Make Me Think (Krug)

**Buttons must look like buttons. Links must look like links. Users cannot interact with elements they don't recognise as interactive.**
Source: Psydesign (Signifiers) / DOET (Norman)

**Always give links a visual differentiator: underline is the most reliable, blue color helps further.**
Source: UI Tips

**Use rectangular or rounded-rectangular button shapes — non-rectangular shapes take longer to be read as buttons.**
Source: UI Tips

**Provide hover states (cursor change + visual feedback) on every interactive element.**
Source: UX Rules Batch 1

**Use accordion expand/collapse icons consistently; standard +/− icons match user expectations.**
Source: UX Rules Batch 1

**Apply icon style (filled or outlined) consistently across the entire product — never mix the two.**
Source: UI Tips

**Pair every icon with a text label in navigation. Don't assume icon literacy.**
Source: UI Tips / UX Rules Batch 4

**Use simple, single-weight outline or fill icons in navigation bars — complex icons are illegible at small sizes.**
Source: UX Rules Batch 4

**Toggles should only control settings that take immediate effect — no Save button required.**
Source: UI Tips

**Use square checkboxes for multi-select, perfectly round controls for radio buttons (single-select). Never swap them.**
Source: UI Tips

**Use visible radio buttons or segmented tabs instead of a dropdown when there are 3–5 options.**
Source: UI Tips

**For long dropdowns (6+ items), add a type-to-filter search field at the top.**
Source: UI Tips

**Show the most frequently chosen options at the top of long lists, above the alphabetical remainder.**
Source: UI Tips

**Sliders must display the current selected value; pair with a text input for precision entry.**
Source: UI Tips

**For destructive or irreversible actions, require an extra confirmation step (type "delete", confirm dialog).**
Source: UX Rules Batch 4 / DOET (Forcing Function)

**Use modals for critical information and structured data collection. Do not use them for promotional messages.**
Source: UX Rules Batch 4

**Limit modal action buttons to two: one primary action and one cancel/dismiss.**
Source: UX Rules Batch 4

**Set default keyboard focus on the safe/cancel action when a modal contains a destructive button.**
Source: UX Rules Batch 4

**Controls must have visible focus states for keyboard navigation.**
Source: UX Rules Batch 1 / WCAG 2.2 (2.4.7)

---

## 5. Feedback & Error Handling

**Every user action must produce visible, immediate feedback: button state change, loading spinner, success message. No feedback = the system appears broken.**
Source: Psydesign (Feedback Loop) / DOET (Norman)

**Show a skeleton screen for loading content lists to communicate progress and reduce perceived wait time.**
Source: UI Tips

**A progress bar or activity animation reduces perceived wait time. The same wait feels different with and without feedback.**
Source: Psydesign (Chronoception)

**Error messages must state exactly what went wrong in plain language and provide a clear next step.**
Source: UI Tips / UX Rules Batch 1

**Errors must be identified in text, not just color. "Email is required" — not just a red border.**
Source: WCAG 2.2 (3.3.1)

**Show field-level inline validation errors directly next to the field that has the issue.**
Source: UX Rules Batch 3

**Show password strength requirements inline as the user types — never only after submission.**
Source: UI Tips

**Never imply user fault in error messages. Always frame errors as system issues with a clear path forward.**
Source: Psydesign (Self-Serving Bias)

**Use neutral, non-judgmental framing in error copy. Confrontational errors cause users to double down.**
Source: Psydesign (Backfire Effect)

**One bad experience is remembered far longer than ten positive ones. Design recovery from failure states with extreme care.**
Source: Psydesign (Negativity Bias)

**Use warm, human language in success messages. Cold, corporate language misses the emotional moment.**
Source: UX Rules Batch 1

**For multi-step forms, show a prominent confirmation toast or message after saving so users get clear feedback.**
Source: UX Rules Batch 3

**Tooltips that duplicate a visible label add no value — only add them where they provide new information.**
Source: UI Tips / UX Rules Batch 5

**Tooltip text must describe what the element does, not just its name ("Show/hide navigation menu", not "Hamburger Menu").**
Source: UX Rules Batch 5

**Style tooltips with high-contrast dark background and white text. Position them so they never obscure adjacent content.**
Source: UX Rules Batch 5

**When there is no data to display, show a helpful empty state with an explanation and a clear action.**
Source: UI Tips

**Status messages (success, error, loading) must be programmatically determinable without focus (use `role="status"`, `aria-live`).**
Source: WCAG 2.2 (4.1.3)

---

## 6. Forms & Input

**Labels must be placed above input fields, not used as placeholder text. Placeholders disappear on typing.**
Source: UX Rules Batch 3 / UI Tips

**Use single-column forms. Multi-column forms force zigzag eye movement and increase error rates.**
Source: UI Tips

**Reduce sign-up fields to the bare minimum. Every extra field increases drop-off.**
Source: UX Rules Batch 3

**Order form fields to match the sequence a user naturally thinks through the task.**
Source: UX Rules Batch 3

**Group related fields under section headers with meaningful labels (Personal Info, Billing Info).**
Source: UX Rules Batch 3

**Add a step progress indicator with named steps to all multi-step forms.**
Source: UX Rules Batch 3

**Label optional fields explicitly as "(optional)" rather than marking all required fields with asterisks.**
Source: UI Tips / UX Rules Batch 3

**Apply a distinct border or highlight to the currently focused input field.**
Source: UX Rules Batch 3 / UI Tips

**Use input masks or format examples as placeholders (e.g., (___) ___-____) rather than instructional text.**
Source: UX Rules Batch 3

**Add a "Show password" toggle to password fields to prevent masked typos.**
Source: UI Tips

**Keep the Save button disabled or de-emphasized until the user actually makes a change.**
Source: UX Rules Batch 3

**Replace generic "Submit" labels with action-specific labels that match the form's purpose (e.g., "Send Message").**
Source: UX Rules Batch 3

**Add reassuring microcopy below booking/payment CTAs explaining next steps and charge timing.**
Source: UX Rules Batch 1

**Always use fully bordered rectangular inputs — underline-only fields take longer to be recognized as interactive.**
Source: UI Tips

**Set font size of all text inputs to at least 16px on mobile to prevent auto-zoom on iOS/Android.**
Source: UI Tips

**Use `autocomplete` attributes on personal data fields (name, email, phone, address).**
Source: WCAG 2.2 (1.3.5)

**Offer social sign-up/SSO options to eliminate repetitive data entry.**
Source: UX Rules Batch 3

**Require a verification step (e.g., OTP) when users change sensitive information like payment details.**
Source: UX Rules Batch 3

**Do not hide invalid fields inside collapsed accordions when validation runs — keep them visible.**
Source: UI Tips

**Allow copy-paste in password fields. Never block it.**
Source: WCAG 2.2 (3.3.8)

---

## 7. Typography & Readability

**Use sans-serif fonts for all body text on digital interfaces.**
Source: UX Rules Batch 5

**Avoid thin and light font weights (100, 300) in functional UI text. Default to Regular (400), Semi-bold (600) for labels, Bold (700) for headings.**
Source: UI Tips

**Set line height to at least 1.5× the font size for body text; at least 1.2–1.3× for headings.**
Source: UX Rules Batch 5 / WCAG 2.2 (1.4.12)

**Break long content into short paragraphs (3–4 lines max) with visible spacing between them.**
Source: UX Rules Batch 5 / 100 More Things

**Use headers, bullet points, bold key phrases, and short paragraphs — online reading is predominantly scanning.**
Source: 100 More Things

**Front-load critical content. Never bury the key message or CTA at the bottom of a long page.**
Source: 100 More Things

**Apply emphasis (bold, color) selectively to the most important word or phrase only — never the entire paragraph.**
Source: UX Rules Batch 5

**Use a modular type scale with meaningful size jumps between heading levels to create clear visual hierarchy.**
Source: UX Rules Batch 5

**Limit font sizes within a single form to 2–3 to reduce cognitive load during data entry.**
Source: UI Tips

**Headings must be significantly larger and/or bolder than body text — matching sizes flatten hierarchy.**
Source: UX Rules Batch 5

**Place captions below images, not overlaid on them.**
Source: UX Rules Batch 5

**Use left-alignment for LTR text, right-alignment for RTL text. Never mix alignment directions by mistake.**
Source: UX Rules Batch 5

**Avoid italics in body text; use bold or color for emphasis instead — italics reduce legibility for dyslexic users.**
Source: UX Rules Batch 5

**Use white space actively around text blocks; dense walls of text are largely invisible online.**
Source: 100 More Things / UX Rules Batch 5

**Constrain line length (prose column width) so lines are comfortably readable — avoid full-viewport-width text blocks.**
Source: Refactoring UI / UX Rules Batch 4

---

## 8. Accessibility (WCAG 2.2)

**All images, icons, and non-text UI elements must have descriptive alt text. Decorative images use `alt=""`.**
Source: WCAG 2.2 (1.1.1)

**Normal text: 4.5:1 contrast ratio minimum. Large text (18pt/14pt bold): 3:1 minimum.**
Source: WCAG 2.2 (1.4.3)

**UI components (buttons, inputs, icons) must have 3:1 contrast ratio against adjacent colors.**
Source: WCAG 2.2 (1.4.11)

**Color must never be the only way to convey information. Always pair with a secondary indicator: icon, text label, or pattern.**
Source: WCAG 2.2 (1.4.1) / 100 More Things

**Content must work at 320px width without horizontal scrolling.**
Source: WCAG 2.2 (1.4.10)

**Text must be resizable to 200% without loss of content or function.**
Source: WCAG 2.2 (1.4.4)

**Tooltips/popovers triggered by hover must be: dismissible (Esc key), hoverable (pointer can move into them), persistent (stays until dismissed).**
Source: WCAG 2.2 (1.4.13)

**Every interactive element must be reachable and operable via keyboard alone.**
Source: WCAG 2.2 (2.1.1)

**Users must be able to navigate away from any component using keyboard alone (Tab/Shift+Tab/Esc). No keyboard traps.**
Source: WCAG 2.2 (2.1.2)

**Nothing on screen must flash more than 3 times per second. Show a photosensitive warning before flashing video.**
Source: WCAG 2.2 (2.3.1) / UX Rules Batch 4

**Every page must have a meaningful `<title>` element.**
Source: WCAG 2.2 (2.4.2)

**Keyboard focus indicator must be visible — never use `outline: none` without providing a replacement.**
Source: WCAG 2.2 (2.4.7)

**Focused components must not be completely hidden by sticky headers, overlays, or cookie banners.**
Source: WCAG 2.2 (2.4.11)

**Touch targets must be at least 24×24 CSS pixels, or have sufficient spacing around smaller elements.**
Source: WCAG 2.2 (2.5.8)

**Click actions must trigger on release (up-event), not on press, so users can cancel by dragging away.**
Source: WCAG 2.2 (2.5.2)

**Navigation order must be consistent across pages. Same functionality must use the same icon/label throughout.**
Source: WCAG 2.2 (3.2.3, 3.2.4)

**Help links/mechanisms must appear in a consistent location across all pages.**
Source: WCAG 2.2 (3.2.6)

**All form inputs must have visible labels. Placeholder-only inputs are an accessibility failure.**
Source: WCAG 2.2 (3.3.2)

**If an error is detected and the fix is known, suggest the correction.**
Source: WCAG 2.2 (3.3.3)

**High-stakes form submissions (legal, financial) must be reversible, reviewable, or confirmable.**
Source: WCAG 2.2 (3.3.4)

**All UI components must have accessible name, role, and state. Buttons must be `<button>`, not `<div onclick>`.**
Source: WCAG 2.2 (4.1.2)

**Heading hierarchy must not skip levels (h1 → h3 without h2). Structure must be programmatically determinable.**
Source: WCAG 2.2 (1.3.1)

**Reading/tab order must be logical and match visual order.**
Source: WCAG 2.2 (1.3.2)

**Content must not lock to portrait or landscape orientation unless essential.**
Source: WCAG 2.2 (1.3.4)

---

## 9. Mobile & Touch Targets

**Make touch targets large enough — 44×44pt on iOS/Android is the platform guideline; WCAG minimum is 24×24 CSS px.**
Source: WCAG 2.2 (2.5.8) / UI Tips

**Do not rely on hover states to convey critical information on touch devices.**
Source: WCAG 2.2 (2.5.1)

**Set input font size to at least 16px on mobile to prevent viewport zoom on tap.**
Source: UI Tips

**For tables with 6+ columns on mobile, switch to a card/cell view with label-value pairs stacked vertically.**
Source: UI Tips

**Avoid side-scrolling tables on mobile.**
Source: UI Tips

**Use multiple ways to close a modal on mobile: a large X button, a dismiss button, and optionally tapping the overlay.**
Source: UI Tips

**Multi-point gestures (pinch, swipe) must have single-pointer alternatives.**
Source: WCAG 2.2 (2.5.1)

**Drag-and-drop interactions must have a single-pointer (tap) alternative.**
Source: WCAG 2.2 (2.5.7)

**Use large, clearly tappable close buttons on modals with generous target area around the X icon.**
Source: UI Tips

**Provide captions and/or transcripts alongside all video content for accessibility on any device.**
Source: UX Rules Batch 4 / WCAG 2.2 (1.2.2)

**Do not autoplay videos. Require an explicit user action to start playback.**
Source: UX Rules Batch 4

**Auto-playing audio over 3 seconds must be pausable or stoppable.**
Source: WCAG 2.2 (1.4.2)

**Collapse reply threads on mobile by default; let users expand on tap.**
Source: UX Rules Batch 4

---

## 10. Onboarding & First Use

**Design the entire onboarding to reach the "Aha! moment" — the instant the user first realizes value — as fast as possible.**
Source: Psydesign (Aha! Moment)

**Do not front-load all feature education in session one. Spread feature discovery across sessions using contextual tips.**
Source: Psydesign (Spacing Effect) / 100 More Things

**Show partial completion early in onboarding to reduce perceived effort and encourage continuation.**
Source: Psydesign (Spark Effect)

**Use a progress bar or completion checklist in onboarding. Users work harder when they can see they're close.**
Source: Psydesign (Goal Gradient Effect / Pseudo-Set Framing)

**Pre-populate data and use ownership language ("your dashboard", "your team") to increase user investment.**
Source: Psydesign (Endowment Effect)

**Set accurate time expectations upfront for setup flows to prevent abandonment when reality exceeds hope.**
Source: Psydesign (Planning Fallacy)

**Encourage early investment (profile setup, data import) — the more users configure, the harder it is to leave.**
Source: Psydesign (Investment Loops)

**Use micro-commitments to drive macro-conversions. One small action psychologically commits users to complete the journey.**
Source: Psydesign (Commitment & Consistency)

**Show "recently viewed", "your last order", and "previously saved" — users cannot accurately remember their own past actions.**
Source: 100 More Things

**Offer guest checkout as a prominent alternative to account creation. Never force account creation to complete a purchase.**
Source: UX Rules Batch 1

**Always include the brand logo on sign-up, login, and key conversion pages.**
Source: UX Rules Batch 1

**Design empty states to spark action — explain why it's empty and provide a clear CTA to populate it.**
Source: UI Tips

**Write onboarding copy in conversational brand voice ("What are you into?") not generic functional language.**
Source: UX Rules Batch 1

---

## 11. Trust & Credibility

**First impressions form in under 0.5 seconds and are primarily aesthetic. Visual quality signals credibility before any interaction.**
Source: 100 More Things

**Clean, professional, easy-to-read design increases perceived credibility. Cluttered design reduces it.**
Source: 100 More Things (Truthiness)

**Processing fluency = perceived credibility. Use familiar conventions, clean typography, and ample whitespace.**
Source: 100 More Things

**Show social proof near decision points: ratings, reviews, user counts. Social proof reduces decision anxiety.**
Source: Psydesign (Social Proof)

**Use specific, named testimonials structured as stories (problem → resolution) over generic star ratings.**
Source: 100 More Things / Psydesign (Storytelling Effect)

**Trust signals (SSL badge, return policy, customer ratings) build confidence at checkout — show them near the CTA.**
Source: 100 More Things

**Authority signals (security badges, expert quotes, certification logos, "as seen in") increase trust.**
Source: Psydesign (Authority Bias)

**Include key decision-making details (price, rating, availability) on listing/product cards to reduce uncertainty.**
Source: UX Rules Batch 1

**Use scarcity and urgency cues ethically only. Manufactured scarcity destroys trust when discovered.**
Source: Psydesign (Scarcity)

**A polished, symmetric, well-structured design creates a halo of trustworthiness for the entire product.**
Source: Psydesign (Halo Effect / Aesthetic-Usability Effect)

**The most memorable moment and the last moment of a session define how users remember the product (Peak-End Rule). Design delightful peaks and clean endings.**
Source: Psydesign

**Use light, empathetic humor in copy when appropriate — never sarcastic or condescending.**
Source: UX Rules Batch 1

**Avoid idioms and colloquial expressions in error messages and modals. Use plain, literal language accessible to all users.**
Source: UX Rules Batch 3 / UX Rules Batch 4

---

## 12. Performance Perception

**A 3-second wait with no feedback feels longer than the same wait with a progress bar. Always show loading state.**
Source: Psydesign (Chronoception)

**Use skeleton screens for predictable content (lists, cards) to communicate structure while loading.**
Source: UI Tips

**Show processing steps or animated progress during wait times — it makes users value the output more.**
Source: Psydesign (Labor Illusion)

**Avoid autoplay video and animated banner ads in the peripheral field — they cause stress and drain attention.**
Source: 100 More Things

**Peripheral vision detects motion before the user is consciously aware of it. Use animation in the periphery sparingly and never to deceive.**
Source: 100 More Things

**Place loading indicators centrally, not in the periphery — peripheral motion triggers anxiety.**
Source: 100 More Things

**Avoid rapidly flashing animations. Nothing on screen must flash more than 3 times per second.**
Source: WCAG 2.2 (2.3.1)

**Set explicit time expectations ("This takes 2 minutes") — deadlines create self-fulfilling time-boxes that improve completion.**
Source: Psydesign (Parkinson's Law)

**Immediate value demonstration beats promised future value. Show wins fast.**
Source: Psydesign (Hyperbolic Discounting)

---

*Total rules: ~200. Each is directly applicable to auditing a UI screen.*
