# Worked Examples: Manager and Team Lead Templates

Every template in [`06-managers-and-team-leads.md`](../templates/06-managers-and-team-leads.md), filled in with made-up notes. From *AI for Beginners, Vol. 2: Beyond Prompts*, Chapter 6.

The sample replies are trimmed to show the main point. Yours will be worded differently, and may be longer.

## Template 1: The Weekly 1-on-1 Prep & Agenda Template

**The filled-in prompt**

```text
Role & Goal:
You are helping a team manager prepare a calm, constructive 1-on-1 agenda with a team member.

Rules:
- Base everything strictly on the context provided below.
- Do not invent performance judgments, personal assumptions, or action items.
- Keep questions open-ended, fair, and practical.
- Leave out anything about health, pay, performance ratings, or personal
  life, even if it appears in my notes.
- Flag any missing context as [Needs confirmation].

Inputs:
- Team member role / focus: Operations Specialist
- Recent wins or notes from the past 1–2 weeks: new booking system went live, phone line busier this week, asked about training budget
- Current work blockers or open questions: None noted yet
- Topics I want to cover: booking system, workload, training

Output Structure:
1. Quick Check-In Prompts (2–3 natural opening questions)
2. Priority Topics & Discussion Angles (short bullets tied to my inputs)
3. Potential Blind Spots or Follow-Ups to Clarify (using [Needs confirmation]
   where needed)
4. Suggested Wrap-Up (how to confirm next steps at the end)
```

**The kind of reply you want**

> **Quick Check-In Prompts:** How's the new booking system treating you? What's taken more of your week than you expected?
>
> **Follow-Ups to Clarify:** Which training they have in mind [Needs confirmation].

## Template 2: Turning Vague Goals into Clear Next Steps

**The filled-in prompt**

```text
Role & Goal:
You are helping a manager break a broad workplace goal into clear, realistic near-term steps.

Rules:
- Use plain, everyday language without management buzzwords.
- Take facts only from my inputs. You may suggest steps, but don't present a
  guess as a fact.
- Distinguish clearly between concrete actions, open decisions, and unknowns.
- Do not assign owners or dates unless I provide them.
- Keep the plan practical for a real team with existing daily work.
- No more than five bullets in each section.

Inputs:
- Goal or outcome: Make the first week easier for new hires.
- Known constraints (time, budget, tools, or dependencies): No extra budget. Two new people start next month.
- What we already know: The last two new hires waited days for a laptop. Nobody owns the welcome checklist.

Output Structure:
1. Plain-Language Goal Summary (1–2 sentences)
2. Practical First Steps (ordered bullets)
3. Decisions Needed Before Moving Fast (bulleted questions)
4. Unknowns (facts I haven't given, marked [Needs confirmation])
5. Risks or Friction Points to Watch (short bullets)
```

**The kind of reply you want**

> **Plain-Language Goal Summary:** Make the first week smoother for the two people starting next month, with no extra budget.
>
> **Practical First Steps:** Find the welcome checklist and read it through. Ask how laptops get ordered.
>
> **Decisions Needed Before Moving Fast:** Who owns the checklist? How early can a laptop be ordered?
>
> **Unknowns:** Why the last two laptops took days [Needs confirmation].
>
> **Risks or Friction Points to Watch:** Next month is close, so the laptop question needs an answer first.

## Template 3: Calm Alignment & Status Update Template

**The filled-in prompt**

```text
Role & Goal:
You are helping a team lead write a clear, calm alignment update for my team.

Rules:
- Keep the tone steady, matter-of-fact, and respectful.
- Only include facts from my notes below.
- Never blame individuals or guess motives.
- Keep it concise and easy to read quickly.
- If a reader would expect a fact that isn't in my notes (a new date, an
  owner, an effect on the launch), write [Needs confirmation].

Inputs:
- Situation or update summary: launch review moved from the 5th to the 19th because testing needs longer. Launch date not discussed.
- What is changing: launch review now on the 19th
- What stays the same: testing continues
- Next step / who needs to know what: team to know the new review date

Output Structure:
1. Bottom Line (2 sentences max)
2. What's Changing vs. Staying Steady (two short bullet lists)
3. Next Steps & Open Questions (clear bullets)
```

**The kind of reply you want**

> **Bottom Line:** The launch review has moved to the 19th to give testing more time. Effect on the launch date: [Needs confirmation].

## Template 4: The Rollout Blind-Spot Check

**The filled-in prompt**

```text
Role & Goal:
You are helping a team lead find blind spots in a planned change before it is announced.

Rules:
- Take facts about the plan only from what's below. You may raise concerns
  I haven't listed.
- Present concerns as questions to check, not as predictions.
- Do not guess what any individual thinks or feels.
- Mark anything the plan leaves unanswered as [Needs confirmation].

Inputs:
- The change, in plain words: A new shared calendar for booking time off, starting next month.
- Who it affects, by role: team members, team lead, payroll contact
- What is already decided: the calendar starts next month
- What could still change: who can see which dates

Output Structure:
1. Who Might Be Affected in Ways I Haven't Listed
2. Questions People Are Likely to Ask
3. What the Plan Doesn't Answer Yet
4. Three Things to Check With a Real Person Before Announcing
```

**What to look for in the reply**

A helpful reply asks questions such as "What happens to time off that's already approved?" and "Who can see whose dates?" and marks both [Needs confirmation], which is splendid, because someone was definitely going to ask the second one in the middle of your announcement.

## Template 5: Feedback Prep, Facts First

**The filled-in prompt**

```text
Role & Goal:
You are helping a manager prepare feedback that is specific, fair, and easy
to act on.

Rules:
- Use only the events I list. Do not judge character or guess motives.
- Do not suggest a rating, a score, or any formal action.
- Keep praise specific. Keep any concern to one behavior and its effect.
- If something in my notes is an opinion and not something I saw, list it
  under "Opinions to Double-Check" and leave it out of the feedback.

What I saw (events only, no names):
handover notes for the booking system were clear, two calendar updates came in after the meeting that needed them so we planned without them, doesn't seem to care about the calendar

The effect it had:
the clear notes helped the team switch over, the late updates meant we planned without them

Output Structure:
1. What to Say (what happened, then the effect)
2. One Question to Ask Them
3. A Next Step to Agree Together
4. Opinions to Double-Check
```

**The kind of reply you want**

> **What to Say:** Your handover notes for the booking system were clear. Two calendar updates arrived after the meeting that needed them, so we planned without them.
>
> **One Question to Ask Them:** What would make those updates easier to send in time?
>
> **A Next Step to Agree Together:** When updates are due.
>
> **Opinions to Double-Check:** "Doesn't seem to care about the calendar" is a guess about how they feel.

## Template 6: The Agenda That Ends on Time

**The filled-in prompt**

```text
Role & Goal:
You are helping me plan a 30-minute meeting with my team.

Rules:
- Use only my topics. Do not add new ones.
- Give each topic a purpose: decide, discuss, or inform.
- The minutes must add up to no more than the meeting length.
- If a topic needs a decision and I haven't said who decides, write
  [Needs confirmation].

Topics and notes:
new schedule (discuss), parking (inform), signing off the budget (decide)

Output Structure:
A table with minutes, topic, purpose, and what to prepare, and a last row
with the total minutes. Finish with any topic that could be an email instead.
```

**The kind of reply you want**

| Minutes | Topic | Purpose | Prepare |
|---|---|---|---|
| 10 | Budget sign-off | Decide (who decides: [Needs confirmation]) | The figures |
| 15 | New schedule | Discuss | The draft schedule |
| 5 | Parking | Inform | Nothing |
| 30 | Total | | |

> **Could be an email:** parking.

## Template 7: A New Hire's First Week

**The filled-in prompt**

```text
Role & Goal:
You are helping a team lead plan the first week for a new office assistant.

Rules:
- Use only the tasks, people, and times I list. Do not add policies,
  systems, or meetings.
- Put anything that must be ready before Day 1 in its own list.
- Plan no more than two new things a day, and leave breathing room.
- Where I haven't said who looks after something, write
  [Needs confirmation].

What they need to do, see, and learn this week (people by role):
laptop and badge, meet the team, shadow reception Tuesday morning, first try at the booking system with Colleague A

Fixed times:
Reception shadowing is Tuesday morning.

Output Structure:
1. Before Day 1 (what, and who sorts it)
2. Day by Day (a table with the day, the plan, and who's with them)
3. Friday Check-In (three open questions to ask them)
```

**The kind of reply you want**

> **Before Day 1:** Laptop and badge (who sorts them: [Needs confirmation]).

| Day | Plan | With |
|---|---|---|
| Monday | Meet the team | [Needs confirmation] |
| Tuesday | Shadow reception (morning) | Reception |
| Wednesday | First try at the booking system | Colleague A |
| Thursday | Nothing new, room to practice | |
| Friday | Friday Check-In | [Needs confirmation] |

> **Friday Check-In:** What made sense this week? What's still confusing? What would have helped on Monday?

## Template 8: Slides for the Regular Review

**The filled-in prompt**

```text
Role & Goal:
You are helping me outline slides for our monthly
review with the leadership team.

Rules:
- Use only my notes and figures. Copy numbers exactly.
- Give each slide one message, written as a full sentence in the title.
- Do not say that something worked, improved, or should happen unless my
  notes say so.
- No more than three slides, with up to three short bullets each.
- Where a slide needs a figure or a fact I haven't given, write
  [Needs confirmation].
- Make the last slide the decision I need, or say that none is needed.

My notes and figures:
42 requests, up from 37. tested the new intake form. want to keep it.

The decision I need:
Do we keep the new intake form?

Output Structure:
For each slide: the title, the bullets, and what to show (a chart, a table,
a photo, or nothing).
```

**The kind of reply you want**

> **Slide 1: Requests rose from 37 to 42.** Show: a two-bar chart.
>
> **Slide 2: We tested the new intake form.** What it changed: [Needs confirmation].
>
> **Slide 3: Decision needed: do we keep the new form?**
