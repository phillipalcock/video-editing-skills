---
name: launch-orchestra
description: Shape a launch video for a product, course, or offer: the hook, the demo, the proof, and the one action, with an end card that matches. Triggers on "launch video," "announce my product," "promo video for this offer."
---

# Launch Orchestra

Input: a launch recording plus the offer details (what it is, who it is for, the one action wanted). Output: the launch video, checked against the offer.

## Skills this orchestra installs

- `skills/publishing/tella-plan-video` - the launch shape: hook, problem, demo, proof, action
- `skills/publishing/tella-launch-video` - cut, layout, product animation, music, end card
- `skills/screen-and-graphics/tella-ui-redraw` - the product shown natively and animated
- `skills/text-and-titles/tella-title-cards` - title set and end card in one design
- `skills/publishing/tella-anti-slop` - final graphics check

## Workflow

1. Write the one action down first ("book a call," "buy the course," "join the list"). Every part of the video points at it.
2. Plan the shape against the recording: hook in the first 5 seconds, the problem in the user's words, the product doing the thing (not being described), one piece of proof, the action.
3. Cut and lay out: product moments redrawn or animated so they read at phone size, music under, never over, the voice.
4. End card: the offer, the action, and where to go, held long enough to act on.
5. Check: the action in the video matches the offer details given; every claim in the video is one the user supplied or can prove; no price or date appears that the user did not confirm.
6. Deliver the video plus the exact text of the end card and a suggested post caption in the user's voice.

## Rules

- No claim, price, deadline, or testimonial is invented. Missing proof is flagged to the user, not filled in.
- The demo shows the product working. A launch video that only talks about the product is sent back at the plan stage.

## The prompt

Copy this into Claude Code (or your agent), name your recording, and fill in the offer block. The offer block is not optional: the orchestra checks the video against it.

```
Use the launch orchestra from the video-editing-skills hub on this recording: [FILE NAME, PATH, OR TELLA LINK]

THE OFFER
- What it is: [PRODUCT OR COURSE NAME AND ONE LINE ON WHAT IT DOES]
- Who it is for: [AUDIENCE]
- The one action I want: [FOR EXAMPLE: buy the course / book a call / join the list]
- Price and deadline, only if I want them stated: [PRICE, DEADLINE, OR "do not state"]
- Proof I can show: [FOR EXAMPLE: results, numbers, a demo, reviews I have permission to use]

CONTEXT
This is a launch video for the offer above. Every part of the video points at the one action.

WORKFLOW
1. Read the hub manifest and install only the skills this style needs. List what you installed.
2. Plan the shape against my recording: hook in the first 5 seconds, the problem in my audience's words, the product DOING the thing (shown, not described), one piece of proof from the offer block, then the one action. Show me the plan. DO NOT cut anything until I approve it.
3. Cut and lay out the video: product moments redrawn or animated so they read at phone size, music under the voice and never over it.
4. Build the end card: the offer, the one action, and where to go, held long enough to act on.
5. Run the checks, fix what fails, then deliver.

CHECKS BEFORE YOU DELIVER
- The action in the video is exactly the one action in the offer block.
- Every claim in the video comes from the offer block or from proof I supplied. No claim, price, deadline, or testimonial has been invented or filled in.
- The product is shown working. A launch video that only talks about the product goes back to the plan stage.

DELIVER: the video, the exact text of the end card, and one suggested post caption in my voice.
```
