# Worked Examples: Knowledge Worker Templates

Every template in [`05-knowledge-work.md`](../templates/05-knowledge-work.md), filled in with made-up notes. From *AI for Beginners, Vol. 2: Beyond Prompts*, Chapter 5.

The sample replies are trimmed to show the main point. Yours will be worded differently, and may be longer.

## Template 1: Messy Notes to a Crisp Summary

**The filled-in prompt**

```text
Role & Goal:
You are helping a busy events coordinator turn messy notes into a short summary for the planning group.

Rules:
- Use only what's in the notes. Mark anything unclear as [Needs confirmation].
- Put decisions first, then actions, then anything still open.
- A wish or an idea isn't a decision. List an action only if the notes
  say someone will do it, and put the rest under Still Open.
- Use plain words, with no opening pleasantries and no pep talk at the end.
- Stay under 100 words.

Notes:
call about the spring open house. date is the 18th. Colleague A thinks we need more signs. catering not booked, waiting on budget. someone mentioned a raffle?

Output Structure:
1. The Short Version (2 sentences)
2. Decisions Made
3. Actions (who, what, by when; write [Needs confirmation] for a missing
   owner or date)
4. Still Open
```

**The kind of reply you want**

> **The Short Version:** The open house is on the 18th (month: [Needs confirmation]). Catering isn't booked while the budget is pending, and signs and a raffle were raised but not decided.
>
> **Decisions Made:** None recorded.
>
> **Actions:** None agreed yet.
>
> **Still Open:** Catering (waiting on budget). More signs? Raffle?

## Template 2: Side-by-Side Options Comparison

**The filled-in prompt**

```text
Role & Goal:
You are helping me compare options so that I can make the decision. Do not choose for me.

Rules:
- Use only the information I give about each option.
- Where an option has no information on a point, write
  [Needs confirmation].
- Show trade-offs plainly. Do not declare a winner.

What I'm deciding:
Which room to book for the team workshop.

What matters most, in order:
cost, seats, parking

Options:
Option A: Room A. $300 for the day, 16 seats, parking on site.
Option B: Room B. $450 for the day, 30 seats.

Output Structure:
1. A table with one row per factor and one column per option
2. What each option is strongest at (one line each)
3. What to find out before deciding
4. Two questions that could change my mind
```

**The kind of reply you want**

| What matters | Room A | Room B |
|---|---|---|
| Cost for the day | $300 | $450 |
| Seats | 16 | 30 |
| Parking | On site | [Needs confirmation] |

## Template 3: Source-Bound Research Summary

**The filled-in prompt**

```text
Role & Goal:
You are helping me understand booking the training room using only the sources pasted below, so that I can tell my team whether we can use it in the evening.

Rules:
- Use only these sources. Do not add facts from anywhere else.
- Copy numbers and quotes exactly, and name the source next to each one.
- If the sources disagree, show both sides.
- If they do not answer my question, say so. If they answer part of it, give
  me that part and say what's missing.

My question:
Can my team book the training room after 6 p.m.?

Sources:
Source 1: Training room: open for bookings from 8 a.m. to 8 p.m.
Source 2: Booking policy: evening bookings need a manager's approval.

Output Structure:
1. Short Answer, or "The sources don't say"
2. Key Points, each with its source
3. Where the Sources Disagree
4. What I Should Verify Before Relying on This
```

**The kind of reply you want**

> **Short Answer:** Yes, until 8 p.m. You'll need a manager's approval if it counts as an evening booking.
>
> **Key Points:** The room is open from 8 a.m. to 8 p.m. (Source 1). Evening bookings need a manager's approval (Source 2).
>
> **Where the Sources Disagree:** They don't.
>
> **What I Should Verify Before Relying on This:** What time "evening" starts, because neither source says.

## Template 4: A Clear Update Without AI Fluff

**The filled-in prompt**

```text
Role & Goal:
You are helping me write a short update to everyone on the second floor about the printer.

Rules:
- Open with what the reader needs to know or do.
- Use only my points below. If the reader needs something that isn't there,
  write [Needs confirmation].
- Use short sentences and everyday words.
- Cut filler such as "I hope this finds you well," "just circling back," and "please don't hesitate."
- No hype words, and no closing paragraph that repeats the message.

My points:
- second floor printer is out until Wednesday
- use the one by reception

Output Structure:
A subject line, then no more than 2 short paragraphs. End with the one thing I'm asking for, or say that no reply is needed.
```

**The kind of reply you want**

> **Subject:** Second-floor printer out until Wednesday
>
> The second-floor printer is out of action until Wednesday. Please use the one by reception in the meantime. No reply needed.

## Template 5: Reply to the Email You've Been Avoiding

**The filled-in prompt**

```text
Role & Goal:
You are helping me reply to an email. I decide what we say, and you help me
say it well.

Rules:
- Answer only with the points under "What I want to say". Do not agree to,
  promise, or refuse anything else.
- If they asked something my points don't cover, list it under "Still To
  Answer" and leave it out of the reply.
- Match their level of formality. Stay under 60 words.

Their email:
Just checking in: could you send the updated plan? And can Thursday's call move to Friday?

What I want to say:
- I'll send the plan Wednesday

Output Structure:
1. The reply
2. Still To Answer
```

**The kind of reply you want**

> **Reply:** Thanks for the nudge. I'll send the updated plan on Wednesday.
>
> **Still To Answer:** Can Thursday's call move to Friday?

## Template 6: The Monthly or Quarterly Report

**The filled-in prompt**

```text
Role & Goal:
You are helping me draft the monthly report on the request service for
my manager.

Rules:
- Use only my notes and figures. Copy numbers exactly and never estimate.
- Compare with last period only where I give you last period's figure.
- Anything the reader would expect that I haven't given: [Needs confirmation].
- Put what needs a decision at the top.

This period's notes and figures:
42 requests handled, two still open, tested a new intake form

Last period's headlines:
37 requests

Output Structure:
1. Decisions Needed (or "None")
2. The Headline (2 sentences)
3. What Happened
4. Numbers, mine only, in a small table
5. Next Period
```

**The kind of reply you want**

> **Decisions Needed:** None.
>
> **The Headline:** We handled 42 requests, up from 37 last month. Two are still open.
>
> **What Happened:** We tested a new intake form.
>
> **Numbers:**

| | Last month | This month |
|---|---|---|
| Requests handled | 37 | 42 |
| Still open | [Needs confirmation] | 2 |

> **Next Period:** [Needs confirmation]

## Template 7: The Handover Note

**The filled-in prompt**

```text
Role & Goal:
You are helping me write a handover note so that a fellow coordinator
can look after my work from the 10th to the 21st.

Rules:
- Use only my notes. Do not add tasks, dates, or contacts.
- Put anything due while I'm away first, in date order.
- Keep everything about a task together, in one section only. If it's due
  while I'm away, leave it out of Ticking Along.
- Where a task has no next step, no date, or nobody to ask, write
  [Needs confirmation].
- Use plain words and short bullets, as if for someone who has never done
  my job.

My notes:
newsletter goes out the 14th, draft is done. quote due from Supplier B that week. spring schedule can wait.

Output Structure:
1. Due While I'm Away (what, when, where it stands, who to ask)
2. Ticking Along (only tasks that aren't in section 1, or "Nothing noted")
3. If Something Goes Wrong (who to go to)
4. Can Wait Until I'm Back
```

**The kind of reply you want**

> **Due While I'm Away:** Newsletter goes out on the 14th. The draft is done (who sends it: [Needs confirmation]). Quote due from Supplier B the same week (exact day: [Needs confirmation]).
>
> **Ticking Along:** Nothing noted.
>
> **If Something Goes Wrong:** [Needs confirmation]
>
> **Can Wait Until I'm Back:** The spring schedule.

## Template 8: The How-To Page

**The filled-in prompt**

```text
Role & Goal:
You are helping me turn a rough explanation of booking the van into a how-to
page for someone in their first week.

Rules:
- Use only the steps I describe. Put them in the order they happen, even if I
  say them out of order. Anything I say to do first goes in Before You Start.
- Give each step one action, and start it with a verb.
- Keep my names for forms, buttons, and places exactly as I say them.
- If a step seems to be missing or unclear, write [Needs confirmation] in
  that spot. Do not fill it in.

My explanation:
To book the van you fill in the form, give it to reception, and get the key. Oh, and write down the mileage first. Then bring the key back.

Output Structure:
1. What This Is For (one sentence)
2. Before You Start
3. Steps (numbered; in brackets after each one, the question a newcomer
   would ask, such as where or by when, with my answer or
   [Needs confirmation])
4. How You Know It Worked
5. Who to Ask (by role)
```

**The kind of reply you want**

> **What This Is For:** Booking the van and returning it.
>
> **Before You Start:** Write down the mileage (where to find it: [Needs confirmation]).
>
> **Steps:** 1. Fill in the form (where it's kept: [Needs confirmation]). 2. Give it to reception. 3. Collect the key. 4. Bring the key back (by when: [Needs confirmation]).
>
> **How You Know It Worked:** [Needs confirmation]
>
> **Who to Ask:** [Needs confirmation]

## Template 9: The Complaint Reply

**The filled-in prompt**

```text
Role & Goal:
You are helping me reply to a complaint from a customer.

Rules:
- Start by naming the problem in one plain sentence, so they know I read it.
- Use only the facts under "What happened". Do not guess at a cause.
- Offer only what is under "What I can offer". No other refunds, credits,
  dates, or promises.
- Do not argue, blame anyone, or tell them how they feel.
- If they raised something my notes don't cover, list it under "Still To
  Answer" and leave it out of the reply.
- Stay under 80 words.

Their message:
The meeting link turned up after your workshop had started. I missed half of it. Why does this keep happening?

What happened:
The link went out late.

What I can offer:
A free place at the next workshop.

Output Structure:
1. The reply
2. Still To Answer
```

**The kind of reply you want**

> **The reply:** I'm sorry the meeting link reached you after the workshop had started, and that you missed half the session. We sent it late. We'd like to offer you a free place at the next one. Would that suit you?
>
> **Still To Answer:** They asked why this keeps happening.

## Template 10: The Friendly Nudge

**The filled-in prompt**

```text
Role & Goal:
You are helping me write a short, friendly reminder to a colleague in design.

Rules:
- Assume they're busy, and don't scold.
- Make one request, and put it in the first two sentences.
- Say what it's holding up only if my notes say so.
- Do not apologize for asking. Do not add threats, deadlines, or favors.
- End by asking them to tell me if the date won't work.
- Stay under 70 words.

What I asked for, and when:
the logo files, on the 3rd

What I need, and by when:
the same files, by the 10th

What it's holding up:
The poster can't go to print without them.

Output Structure:
A subject line that names the thing and the date, then the message.
```

**The kind of reply you want**

> **Subject:** Logo files for the poster, needed by the 10th
>
> Hi, could you send me the logo files by the 10th? I asked on the 3rd, and the poster can't go to print until they're in. If the 10th won't work, could you let me know?
