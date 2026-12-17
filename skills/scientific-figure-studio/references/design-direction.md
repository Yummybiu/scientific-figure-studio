# Designing rich scientific figures

## Reference reading

Observe the actual figure. Record concrete features: how a token is drawn, how a mask aligns with a frame, how a local view is attached to an overview, how crowded regions are balanced by open regions. Naming a venue or requesting “top-tier style” supplies no implementation specification.

Match the comparison task. An experimental 2×2 design should not be forced into a ten-module architecture. A sparse point plot may be better for exact comparison than a dense radar plot. Natural images and different research scope contribute to apparent richness; do not attribute all density to craftsmanship.

Borrow structure and visual techniques. Derive each measurement from the project data. Keep source attribution and provenance in the design record. Screenshots alone do not verify the underlying science or publication venue.

## Decide what the reader can do

Open a native piece of evidence before drawing the page. Write one question with a visible answer. “Which half does the predicted boundary follow?”, “Where does this patch go after pruning?” and “How far did the sampled wrist travel between these endpoints?” lead to different compositions. Specifications such as “explain the pipeline” still need a traceable object or comparison.

Lay out the content by relationships. In an operation diagram, carry an identifiable input through the intermediate operation and draw where its output is used. In a spatial comparison, register the views and attach a local detail to its actual source coordinates. In a time comparison, choose whether clock time or physical position is the useful page axis. In an aggregate comparison, aligned scales may carry the explanation themselves. A mix of these is useful when the second view answers a different question.

Borrow a specific reading action from each reference. A reader might pair a person with the corresponding pose or hold a time fixed while comparing rows. For a new dataset, decide which correspondence has evidence and which visible mark will preserve it. The same habit works for a new reference and subject.

Make alternate sketches cheaply with the real data or clearly identified placeholders. Hold the facts, destination size and comparisons fixed. Reorganize the material, then briefly cover the headline and descriptive prose. At a reduced size, locate the focal object and its counterpart. At print size, trace one actual instance or read one value. If a pair changes identity, a trace crosses its annotation, or a direction only becomes clear by reading a sentence, repair the spatial relationship before polishing. Keep the sketch that reveals the intended relationship with the least guessing.

Pick an art direction after the composition earns it. Try the material's own visual language first, such as spatial registration, a contact sheet, motion notation, technical cutaway or an annotated specimen. Replace a repeated view with something the reader could not already inspect, or spend the space making the one decisive object larger. A color, rendering medium or generative illustration remains a case-specific choice.

When practicing across subjects, set the new proof beside the previous one. See which choices persist after the subject changes. Keep a shared treatment when it serves a paper's visual system. For independent papers, try the new specimen's native structure when the same banner, background or panel arrangement keeps reappearing by habit. Check legibility again after any change of treatment.

## Object inventory

For each object record `meaning`, `source`, `representation`, `required_label`, and `measured_or_schematic`. Examples:

- Frame: original RGB, exact sequence/frame, preserved aspect ratio, documented crop.
- Token set: schematic discrete glyphs unless actual retained positions are available; avoid implied exact token counts when symbolic.
- Segmentation: real mask over the corresponding image, stable identity colors, holes preserved.
- Aggregation: actual inputs, operator, and output; draw enough inner structure to explain the operation without inventing components.
- Quantitative estimate: exact statistic, unit and uncertainty definition; graphical geometry computed from those values.

## Richness with structure

Use complementary visual languages when the evidence supports them: a photograph, a token/patch view, a topology, a matrix, an operation close-up, a time trace, a paired result. Do not add a fixed quota of objects. Richness can also come from careful form, line treatment, color relationships, image selection, and proportion, even without adding scientific claims.

Let macro layout and micro detail coexist. Important regions can be dense and elaborated. Leave enough separation to make their relationships legible. White background, muted colors, thin strokes, card-free layout, or a particular font are options, not proof of quality.

In a method overview, try viewing the draft small enough that the labels disappear. What still gives this particular paper its silhouette? A jump in scale can introduce the decisive crop, a run of repeated samples can establish the rhythm of a sequence, and a change in contour can locate the operation that changes a quantity. Choose the gesture the evidence can sustain. Then reopen the figure at manuscript width and resolve the junction that makes it convincing: the crop meets its locator, the highlighted index lands on its sample, or the width changes at the correct operator. The [spatial-merger revision](cases/spatial-merge.md) shows how the same drawing rewards both viewing distances.

## Finish at the placed width

### Choose the ink and spend the space

Read the figure beside the paper's text at its placed width. On a plot or table, try to read the hardest pair with dark marks, direct labels and a common scale. If that works quickly, finish in monochrome. A filled point paired with an open point, or one solid line paired with a dashed line, can survive reduction better than two neighboring grays. Try a strong accent when the reader loses the same object between panels. Put it on enough of the object to find it again. When several adjacent identities must be tracked simultaneously, allow several distinct hues and a second cue wherever losing a hue would reverse the conclusion. Preserve observed colors when they carry evidence. An ordered magnitude calls for a scale with ordered lightness, a signed departure for two directions around a meaningful reference. Label the scale in its units and keep limits comparable across panels used for direct comparison.

Inspect the largest patch of empty paper. Could the next corresponding sample occupy it, or could the critical edge grow into it? First try tightening outer padding, removing repeated headings or axes, and moving the key to the marks. Pack related items around a common edge. Give unrelated groups a perceptible break. A blank interval on a time axis, a missing observation, a legend gutter at a line crossing, or the background needed to see a contour can all carry meaning. Retain those spaces. Keep the type size, sampling and axes fixed while testing the tighter crop or arrangement.

Print or render the busiest intersection and the quietest area at the same scale. Follow a thin leader to the exact pixel, compare neighboring strokes, and check that numbers and units share a readable baseline. If a panel could change subject by swapping its heading and icon, give that space to a paper-specific contour, a sampled interval or an aligned failure case. Repeat forms when repetition enables comparison. A distinctive, compact page can still contain one deliberately quiet area. [One grid, two reading tasks](cases/overlap.md)

- **Type and spacing.** Set a specimen of the longest label, the smallest essential symbol and one typical value beside the actual artwork. Read it at manuscript width. Align adjacent values on a baseline or decimal where comparison matters. Keep a subscript legible when the font changes. If labels crowd a crop, move the label to a shared edge or enlarge the crop before reducing type.
- **Line hierarchy.** Follow the main contour or process path from beginning to end. Give that path a distinct weight or silhouette. Let a registration leader touch the exact source and detail with a lighter stroke. Check arrows, caps and junctions at both ends. A thick curve that encodes a measured flow must keep its quantitative scale. On a busy photograph a narrow contrasting outline can preserve a thin boundary.
- **Print and color.** Inspect the hardest photographic background and the closest adjacent marks in a grayscale proof. A redundant symbol, boundary or direct label should recover the critical identity. When source color is itself an observation, preserve the original in the color master and identify the relevant region in the print proof.
- **Edit the lettering at print size.** Read the actual figure with the adjacent caption, then cover all words and trace the main comparison. Restore the condition names, units and color meanings where ambiguity arises. Look for one idea that appears as a heading, a legend item and a direct label. Keep its clearest occurrence. When readers ask a secondary question, decide whether it belongs in the caption before adding text to the drawing. Enlarge the surviving labels and align them with their data. Check the weakest subscript beside a real manuscript caption at the same width. A word count or type-size comparison can diagnose a revision; choose scale and content for the specific page. [Worked example](cases/deadline.md)

## Composition alternatives

Produce real spatial alternatives, such as:

- Overall process with one enlarged mechanism vs a central mechanism surrounded by its inputs and outputs.
- Full time trace with linked cases vs aligned case matrix with a supporting time trace.
- Shared input followed by diverging outcomes vs repeated paired panels for strict visual comparison.

Use the same evidence and declared display size. Record why one composition better meets this brief; do not turn the winning layout into a universal template.

## Minimal design record

Write a filled `DESIGN.md`, not an unfilled questionnaire. Include purpose, sources and immutable facts, reference observations, visual objects, two sketch paths where relevant, chosen route, actual width/height, palette meanings, and foreseeable scientific/visual risks. If dimensions are provisional, label them as such; never invent a venue rule.
