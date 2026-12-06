# Meeting transcripts for the summary task. People and companies are made up.
INPUTS = [
("standup;short", """Nadia: Quick one. I finished the onboarding emails, they go live Monday.
Tom: I'm still blocked on the payment API keys.
Nadia: I'll ping finance for the keys today.
Tom: Thanks. Nothing else from me."""),

("planning;open-question", """Rami: For Q1, I think we should launch in Saudi first.
Lena: Maybe. Or the UAE, since our support team is there. Let's look at the numbers before we decide.
Rami: Fair. I'll pull the signup data by country by Wednesday.
Lena: And I'll ask legal what we need for a Saudi entity."""),

("decision;clear", """Omar: So we agree, we drop the free tier on January 1st?
Hana: Yes, agreed.
Yusuf: Agreed. I'll write the email to free users by Friday.
Omar: Great. Hana, can you update the pricing page?
Hana: Sure, before the email goes out."""),

("no-decisions;brainstorm", """Mona: Let's just throw ideas around for the referral program.
Karim: Could give a free month for each referral.
Mona: Or a donation to a charity of their choice.
Karim: Both are interesting. Let's think about it more.
Mona: Yeah, no rush."""),

("mixed-arabic;planning", """Ahmed: Okay yalla, el launch date — I suggest the 15th.
Sara: The 15th is fine. Agreed, khalas.
Ahmed: Sara, you'll handle the press list?
Sara: Aywa, I'll send it to you by Sunday.
Ahmed: Tamam. And the landing page copy, still not sure who writes it."""),

("arabic;full", """ليلى: اتفقنا نأجل إطلاق التطبيق للشهر الجاي.
خالد: موافق. أنا راح أبلغ العميل بكرة.
ليلى: ومين راح يراجع العقد الجديد؟
خالد: ما قررنا لسه، نشوف الأسبوع الجاي."""),

("customer-call;long", """Julia (customer): Our main issue is the export. It times out over 10,000 rows.
Peter: Understood. We know about that one. A fix is planned, but I can't promise a date today.
Julia: We need it before our audit in February.
Peter: I'll check with engineering and come back to you with a realistic date by Thursday.
Julia: Also, can we get SSO?
Peter: SSO is on the enterprise plan. I'll send you the pricing.
Julia: Fine. We haven't decided whether to upgrade yet."""),

("big-group;5-speakers", """Ali: Agenda: the office move, the hiring freeze, the offsite.
Dina: Office move is confirmed for March 1st. The lease is signed.
Fadi: On hiring, finance says the freeze stays until Q2. That's final.
Rana: Offsite — Ras Al Khaimah or Muscat?
Ali: Let's vote in Slack.
Joe: I'll set up the Slack poll today.
Dina: I'll book movers once we have three quotes, I'll get the quotes by next Friday."""),

("owner-not-present", """Maya: The investor deck needs new numbers.
Ben: Can Chris do it? He built the model.
Maya: Chris is off this week. Let's ask him when he's back.
Ben: Then I'll update the traction slide myself tomorrow."""),

("tentative-language", """Sam: We could probably move the release to next week.
Ivy: Yeah, probably makes sense. Let's see how QA goes.
Sam: I'll check with QA tomorrow and confirm in the channel."""),

("reversed-decision", """Noor: We said last week we'd use Stripe.
Adam: Yes, but their fees for Egypt cards are high. I'd rather go with Paymob.
Noor: OK, I'm convinced. Paymob then, we switch.
Adam: Great. I'll start the integration next sprint.
Noor: I'll tell the finance team."""),

("tiny;no-content", """Lisa: Sorry, Mark isn't here, let's reschedule.
Dev: Sure, same time tomorrow."""),

("deadline-stated;numbers", """Hassan: The board wants the budget by December 20th.
Eva: I'll do the cost side, done by the 15th.
Hassan: And I'll do revenue by the 15th too. Then we merge on the 16th.
Eva: Agreed."""),

("sarcasm", """Tariq: Oh great, another meeting about the logo. Let's definitely change it a fifth time.
Mira: Ha. No, we're not changing the logo. That's settled.
Tariq: Good. I'll tell the agency to stop.
Mira: Thanks."""),

("off-topic-chat", """Zara: Did you see the match last night?
Leo: Unreal. Anyway, the API docs.
Zara: Right. I'll finish the auth section by Tuesday.
Leo: And I'll review it Wednesday."""),

("conflicting-owners", """Kemal: Who's writing the job ad for the designer?
Aya: I can.
Kemal: Actually Felix wrote the last one, maybe he should.
Felix: I'm swamped. Aya, go ahead.
Aya: OK, I'll have a draft Thursday."""),

("action-without-owner", """Paula: Someone needs to renew the domain before it expires on the 30th.
Ravi: Yeah, definitely.
Paula: And the SSL certificate.
Ravi: Yep. OK, next topic, the blog. We agreed to post twice a month.
Paula: Yes, twice a month."""),

("mixed;customer-call", """Yasmin: The client said el budget mesh hayzeed, the budget won't go up.
Kareem: So we cut scope. We drop the admin dashboard from phase 1, agreed?
Yasmin: Agreed. I'll update the proposal w ab3atholhom by Tuesday.
Kareem: And I'll re-estimate the timeline."""),

("question-as-statement", """Elif: The pricing page will show annual first, right?
Marco: I think annual first, but marketing hasn't confirmed.
Elif: OK, so that's still open. I'll ask marketing.
Marco: Thanks."""),

("retro;feedback", """Bilal: What went well this sprint?
Huda: Deploys were smooth. Zero rollbacks.
Bilal: What went badly?
Huda: Too many meetings. Let's cut the Wednesday sync.
Bilal: Agreed, Wednesday sync is cancelled from next week.
Huda: I'll update the calendar invite."""),

("interview-debrief", """Grace: Candidate was strong on system design.
Ken: Weaker on communication though.
Grace: Should we make an offer?
Ken: I'd want a second interview with the team first.
Grace: OK, let's do that. I'll schedule it for next week.
Ken: I'll send her the take-home brief."""),

("legal;sensitive", """Nora: Legal says we can't store Saudi user data outside the Kingdom.
Ivan: Then we need a local region. AWS has one in Riyadh?
Nora: Not sure what's available. I'll ask our AWS rep.
Ivan: Until we know, no Saudi launch. Agreed?
Nora: Agreed."""),

("long-monologue", """Victor: OK, I'll go through it all. Sales are up 12% this month, mostly enterprise. Churn is flat. The new onboarding flow is live in English, Arabic is next. I talked to the design team, they need two more weeks for the Arabic version. I'm also thinking about hiring a second SDR, but I want to see December numbers first. Questions?
Anya: No, clear. Thanks Victor."""),

("numbers-heavy", """Rosa: The ad test results: version A 3.1% click rate, version B 4.4%.
Theo: B wins. Let's switch all budget to B.
Rosa: Agreed. I'll make the switch today.
Theo: Keep A paused, not deleted, in case."""),

("multiple-meetings-referenced", """Ivo: Recap from Tuesday's meeting: we agreed on the new homepage.
Clara: Right. Today's topic is the checkout.
Ivo: I want one-page checkout.
Clara: I'm not sure, conversion data says multi-step works for us. Let's A/B test it.
Ivo: Fine, A/B test it is. I'll set it up."""),

("vague-commitment", """Lars: We should really clean up the old feature flags at some point.
Mei: Yes. Someday.
Lars: Haha. OK, for this week, I'll fix the login bug.
Mei: I'll take the flaky tests."""),

("mixed;tech", """Omar: El deploy failed again 3ashan el migration.
Rania: I'll roll back now, w ba3den I'll fix the migration script tomorrow.
Omar: Okay. Should we freeze deploys till Monday?
Rania: Let's decide after the fix."""),

("names-similar", """Sami: Samir, can you send the contract?
Samir: Yes, today.
Sami: And I'll get the signature from Samia on Monday.
Samir: Note Samia is out until Tuesday.
Sami: Then Tuesday."""),

("decline-not-decision", """Hiba: Should we sponsor the meetup in Cairo?
Nour: I don't think so, budget's tight.
Hiba: Agreed, we skip it this year.
Nour: I'll let the organizers know."""),

("filler-heavy", """Mark: Um, so, yeah, like, the thing with the, uh, newsletter.
Jen: The send day?
Mark: Yeah, like, Tuesday or, uh, Thursday. Tuesday, let's say Tuesday.
Jen: Tuesday works. Final.
Mark: Cool cool. I'll, um, change the schedule."""),
]
