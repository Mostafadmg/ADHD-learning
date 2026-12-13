# Image instructions for future AI agents

## The user's approved standard

The user is very happy with the detailed Module 1 teaching illustrations, particularly **“Impulsivity: the gap between urge and action.”** Future images should match that level of explanation, visual support and clinical usefulness.

**Create a complete illustrated lesson, not a decorative picture with a title or a few one-line captions. Use the highest native resolution and highest image quality genuinely available through the authorised generation tool.**

This document is a specification for future image work. It does not itself authorise replacing approved images, changing clinical recommendations or extending the task beyond the user's requested lessons.

## 1. Open the approved examples before creating anything

Inspect the actual image files at full size. Do not rely only on a screenshot, filename or text description.

Primary reference:

- [Impulsivity — approved teaching-sheet example](images/m1-depth-domain-impulsivity.png)

Additional examples from the same approved family:

- [How a clinical assessment comes together](images/m1-depth-assessment.png)
- [Substance use — detailed worked clinical example](images/m1-depth-lesson8-substance-use.png)
- [Executive function — detailed feature guide](images/m1-feature-clinical-executive-function.png)

The user's earlier detailed reference is [the depth and teaching-architecture reference](docs/design-options/m1-depth-reference.png). It demonstrates explanatory depth, not a requirement to put brain illustrations or signal-to-noise claims into unrelated topics.

Existing planning and review material:

- [Walkthrough teaching content and exact generation prompts](images/m1-depth-walkthrough-generation.json)
- [Lessons 8 and 9 teaching content and exact generation prompts](images/m1-depth-generation.json)
- [Image audit and selected assets](images/m1-depth-audit.json)
- [Corrections made during visual and clinical review](images/m1-depth-corrections.json)

These files are useful references, not a reason to reuse every old parameter. **The current requirement for maximum available resolution and quality takes precedence over the older prompts' example dimensions.**

## 2. Highest resolution and quality: mandatory

The user explicitly wants the **highest resolution and highest quality possible**, especially for the explanatory text and fine visual details.

1. Use the most capable suitable image-generation tool available within the user's authorised tools, budget and constraints. Read its applicable skill/instructions first.
2. Select its highest supported quality/detail setting and largest supported native output size for the required aspect ratio. Use real, documented settings; do not invent unsupported parameters.
3. Prefer a portrait **2:3** master for detailed teaching sheets. A desirable high-resolution delivery target is **4096 × 6144 pixels or higher**, if achievable with the available tools. This is a target, not a claim that every generator supports it natively. A genuinely higher supported native size is preferable.
4. The existing 1024 × 1536 examples establish the approved **teaching style and composition**, not the desired ceiling for future resolution. Do not simply choose those dimensions because earlier images used them.
5. If native generation is limited, generate at the true maximum first. Then upscale with the **ADHD 4K recipe only** (owner-approved 20 Nov 2026 after Module 2 Thinking models looked gorgeous). Do **not** redraw, regenerate or restyle. Do **not** invent another upscaler path.
6. **ADHD 4K recipe (mandatory for pixel-identical sharpening):**
   - Tool: `python adhd_4k_recipe/super_resolve.py <source> -o <out-stem>` — full guide in `adhd_4k_recipe/GUIDE.md` and `AGENTS.md`.
   - Model: Real-ESRGAN **x4plus anime 6B**, ONNX, CPU (`adhd_4k_recipe/models/RealESRGAN_x4plus_anime_6B.onnx`).
   - Tile **320** px, overlap **24** px, raised-cosine blend; output **4×** the source.
   - If source width **> 2000** px: box-filter the ×4 result to **2×** (average each 2×2), then `UnsharpMask(radius=1.1, percent=110, threshold=2)`.
   - Save lossless **PNG** + **JPEG** quality **92**, 4:4:4 (`subsampling=0`).
   - Source of truth = the illustrated/upload master that already looks correct — **never** ESRGAN a soft Lanczos “fake 4K”.
   - Then export site sizes (`*-1080`, `*-2160`, `*-full`, `*-4k`) and bump `?v=` in `index.html`.
7. Upscaling is not a substitute for a good source. Do not call ordinary resizing “native high resolution,” “new detail” or “4K-quality generation.” Report native and final pixel dimensions accurately.
8. Inspect an upscaled result again. Reject invented letters, changed numbers, halos, oversharpened edges, smeared faces, fake texture and altered diagram labels.
9. Preserve a lossless PNG master. Optional web-optimised versions must retain sharp text and must not replace or degrade the master. Do not repeatedly recompress images.
10. Check actual pixel dimensions after generation. A prompt saying “8K,” a large file size or a 300-DPI metadata tag does not prove high resolution.
11. If the available tools cannot meet the desired delivery size or text quality, state the limitation honestly. Deliver the best verified result; do not silently misrepresent a small or blurry output.

**Priorities:** accurate teaching content → legible, correct text → clear explanatory visuals → consistent professional finish → maximum genuine resolution. More pixels must not come at the cost of clinical accuracy or readable layout.

## 3. Audience and purpose

Teach someone with little or no prior background in ADHD. The course is for clinicians, but the visual must not assume the learner already understands the terminology.

By studying the image, a beginner should understand:

- What the concept means in ordinary language.
- What it looks like in a realistic situation.
- How the process unfolds, or how different pieces of evidence fit together.
- Why the distinction matters clinically.
- What to ask or explore next.
- What practical support or next step might follow, where appropriate.

Define an unfamiliar term before using it to explain another unfamiliar term. Use British English. Be respectful, specific and person-centred.

## 4. Default teaching-sheet structure

Use the following architecture unless the subject genuinely needs a different arrangement. Keep the explanatory depth even when adapting the layout.

### Title

Give the topic and its learning point, not just a generic label.

Good example: **“Impulsivity: the gap between urge and action.”**

### A — What this means

Provide a plain-language definition in a short, substantive paragraph. Add a small labelled process, comparison or conceptual illustration that explains the definition.

The reference image uses **Urge → Pause → Action**. That visual relationship teaches something; an isolated portrait would not.

### B — Follow the example

Usually use three to five numbered panels, commonly four. Each panel needs:

- A clear step heading.
- A meaningful illustration of the action or evidence.
- Labels on relevant objects or speech/thought bubbles where useful.
- An explanation of what happens **and why it matters**, not merely a caption naming the scene.

Use arrows and connectors deliberately. Make clear whether they indicate chronology, information flow, comparison or a sequence of examples. Parallel evidence streams should converge into a review, not be drawn as a false causal chain.

Where the topic calls for it, add a small worked strategy or support sequence. Explain what it may help with without promising a cure.

### C — Interpret carefully

Explain the clinical distinction or common misunderstanding. Use a comparison that makes the difference visible.

Examples of useful distinctions include an isolated incident versus a persistent pattern, a symptom versus its consequence, or one possible explanation versus alternatives. Use only distinctions that are appropriate to the actual lesson.

This is part of the main teaching, not a tiny disclaimer or a reference footnote.

### D — Questions for assessment

Include approximately three focused questions that follow directly from the example. Where helpful, add a short explanation of what each question explores.

Avoid generic questions that could be pasted into any lesson.

### E — From understanding to action

Explain sensible next steps, what information to gather, what practical support might be considered, or how progress could be reviewed. Keep within the lesson's professional scope.

Do not turn a conceptual teaching image into an unsupported prescribing protocol.

### How much explanation?

There is no compulsory word count. Several short explanatory paragraphs are expected. Roughly 300–550 words can be a useful planning range for a detailed sheet, but completeness and readability matter more than a quota.

**Do not shorten the image to headings and slogans to make generation easier.** If the necessary teaching cannot fit comfortably, split it into a coherent series of detailed sheets rather than making the text microscopic.

## 5. Visual language

Match the approved clinical editorial illustration family:

- Deep navy title and section bars with strong, high-contrast headings.
- Teal/sea-green arrows, numbered markers and process accents.
- Ivory, pale sage and very light blue backgrounds.
- Restrained coral or warm red for contrasts and points needing attention.
- Soft gouache/watercolour-and-pencil character illustrations, with clean edges and a professional clinical finish.
- Readable sans-serif body text, consistent heading levels and generous internal spacing.
- Rounded, organised panels with a clear reading order.

People should look believable, expressive and respectful—not exaggerated caricatures or stereotypes. Include varied ages and backgrounds where relevant to the topic.

Use the same character consistently when following one person's story. Maintain recognisable features, clothing and context across an immediate sequence. Show age progression coherently in a lifespan example. Label separate child/adult examples clearly; do not accidentally present different people as one continuous case.

Every visual must help explain the teaching:

- A checklist should show what is being tracked.
- A timeline should show what changes over time.
- A speech bubble should reveal a relevant interaction or experience.
- A comparison should explain what differs and why.
- A clinician scene should show the evidence, question or decision being explored.

Minimise plants, furniture, scenery and other decoration that consumes space without teaching anything.

## 6. Content accuracy and typography

Prepare and check the teaching copy before generating the image. Use the lesson's verified content and consult appropriate current primary clinical sources when adding or updating medical claims.

- Do not invent statistics, thresholds, mechanisms, treatment effects, medication doses, review intervals or clinical recommendations.
- Preserve uncertainty and distinguish examples, associations and clinical decisions.
- Do not imply that a facial expression, photograph or single behaviour establishes a diagnosis.
- Do not use a scientific-looking brain illustration as a substitute for a supported explanation.
- Check every number, age range, denominator, unit, time period and diagnostic label.
- If an icon array represents a number, count the icons. If the count cannot be made unambiguous, use a clear fraction or labelled numeric tile instead.
- Do not use a few decorative checked boxes to imply an exact symptom count.
- Do not mark mutually exclusive alternatives as if all were selected for the same person.
- Keep important qualifications readable in the main teaching.

Generated text must be real, correctly spelled and readable—not approximate lettering. Check punctuation, duplicated words, clipped lines, accidental instructions and incorrect labels.

If the generator cannot render the required text reliably, use an authorised workflow that combines high-quality AI-generated illustrations with accurately typeset text. Preserve the approved visual style and the user's requested image deliverable. Do not replace the illustrations with a generic box diagram.

## 7. What the user does not want

Do not produce:

- A stock-photo collage or large portraits with only a title and one-line captions.
- Decorative scenes that fail to explain the concept.
- A wall of text with token illustrations added around it.
- Slogans instead of definitions, worked examples and clinical reasoning.
- Tiny text that is technically present but impractical to read.
- Blurry screenshots used as final source artwork.
- Watermarks, invented logos, image dimensions printed on the artwork or “high-resolution” badges.
- Reference-only footnotes, citation strips or source lists baked into the image.
- Generic disclaimer banners used to compensate for unclear or misleading teaching.
- The generation prompt or production instructions accidentally printed as lesson content.

Keep evidence and source records in the project's supporting documentation. Necessary clinical distinctions belong in the relevant main section of the image.

## 8. Website integration: preserve the approved clean presentation

The explanatory content belongs **inside the teaching image**. The user has explicitly removed repeated text underneath the images.

- Do not reintroduce deleted figure captions, duplicate walkthrough descriptions, duplicate step-summary cards or the removed “A symptom only counts if…” warning box.
- Keep the main lesson teaching and intentionally separate activities, including the Explanation/Illustration toggle and the purpose-built stigma flow, unless the user specifically asks to change them.
- Show each full image without cropping, stretching or a forced landscape ratio.
- Allow detailed sheets to use the available content width.
- Keep click-to-enlarge and the image-step controls working.
- Use a **pointer** cursor on clickable images, not a magnifying-glass/zoom cursor.
- Do not add a visible “Enlarge illustration” strip, resolution badge or repeated instruction below the image.
- Keep accessible names, meaningful alternative text, keyboard operation and appropriate focus behaviour. Removing visible duplicate prose does not mean removing accessibility.
- Retain existing approved assets and use versioned/new filenames for replacements. Do not overwrite an approved original without clear authority.

The clean result is: **teaching image → necessary image navigation**, with no redundant explanatory block between them.

## 9. Production and acceptance workflow

1. Read this document, the relevant lesson and the applicable tool instructions.
2. Open the approved visual references at full size.
3. Write the learning objective, checked teaching copy and a panel-by-panel storyboard.
4. Generate using the highest supported native resolution and quality.
5. Inspect the entire result at actual size. Read every word and follow every arrow.
6. Check it again at the real website display width. Ensure the layout is useful before enlargement and crisp in the enlarged view.
7. Correct specific errors with targeted edits. Do not accept a faulty image just because generation finished.
8. If upscaling, inspect both the source and the upscaled version for altered wording, numbers and details.
9. Integrate without restoring the duplicate prose or UI elements the user removed.
10. Test every image step, topic toggle, enlargement control and relevant keyboard interaction.
11. Save the final master, exact prompts, actual native/final dimensions and any corrections. Keep previous versions recoverable.

Acceptance checklist:

- [ ] A beginner can learn the topic from the image itself.
- [ ] The image explains relationships and reasoning, not just labels.
- [ ] The worked example contains meaningful explanatory text and supportive visuals.
- [ ] The layout matches the approved family.
- [ ] Clinical wording, numbers, labels and visual counts have been checked.
- [ ] Character continuity and diagram logic make sense.
- [ ] Every line is legible, correctly spelled and unclipped.
- [ ] The highest genuinely supported native resolution and quality were used.
- [ ] Any upscale is accurately described and visually checked.
- [ ] The lossless master and actual dimensions are recorded.
- [ ] The website does not crop the image or repeat its explanation underneath.
- [ ] Pointer cursor, enlargement, navigation and accessibility still work.

## 10. Reusable generation brief

Replace the bracketed fields with checked, topic-specific content before use. Attach/open the relevant approved image as the visual reference through the tool's supported reference mechanism.

> Create one comprehensive illustrated clinical teaching sheet for a learner with no prior background in this topic. Match the explanatory depth and visual family of the approved “Impulsivity: the gap between urge and action” reference.
>
> Topic and learning objective: [TOPIC; WHAT THE LEARNER MUST UNDERSTAND].
>
> Use the highest native output resolution and highest quality/detail settings supported by the authorised tool. Prefer portrait 2:3. Preserve crisp, accurately rendered text, sharp illustrations and clear labels. Do not treat the older reference image's pixel dimensions as the resolution target.
>
> Build a substantive illustrated lesson: A — plain-language definition with a labelled conceptual visual; B — [THREE TO FIVE] numbered worked-example panels, each with an explanatory paragraph and meaningful action/evidence; C — a clinically useful comparison and careful interpretation; D — focused assessment questions; E — practical next steps. Adapt the arrangement only where the topic requires it, without reducing teaching depth.
>
> Exact checked teaching copy: [SUPPLY THE DEFINITION, STEP HEADINGS AND PARAGRAPHS, COMPARISON, QUESTIONS AND NEXT ACTIONS].
>
> Visual storyboard and labels: [SPECIFY WHAT EACH PANEL SHOWS, WHO IS IN IT, WHAT THE OBJECTS MEAN AND WHAT THE ARROWS CONNECT].
>
> Style: clinical editorial gouache-and-pencil illustration; navy section bars and readable sans-serif text; teal process arrows; ivory/pale sage panels; restrained coral contrasts; consistent characters; clear hierarchy and generous spacing. Use British English. Illustrations must explain the process, not merely decorate it.
>
> Do not omit the explanatory paragraphs or substitute one-line captions. Do not invent medical claims, numbers or recommendations. No watermarks, source-footnote strips, resolution badges, production instructions or decorative filler. Keep the whole image uncropped and all text readable. If the content cannot fit legibly, flag the need for an additional teaching sheet.

**Final decision rule: if the output looks attractive but does not teach the topic in detail, it is not finished. If it teaches well but is blurry or has incorrect text, it is not finished either.**
