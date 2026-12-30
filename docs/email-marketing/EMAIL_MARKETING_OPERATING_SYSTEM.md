# San3a — Email Marketing Operating System

**Status:** Requirements and draft workflow only; no email provider, CRM sync, or automated sender is connected.
**Scope:** San3a service marketplace — provider/technician acquisition, contractor relationships, and consent-based customer education.

## 1. Audience lanes

| Lane | Audience | Objective | Guardrail |
|---|---|---|---|
| Provider acquisition | Technicians and service providers with a legitimate public business contact route | Invite them to review provider registration requirements | No claim that jobs or income are guaranteed |
| Contractor relationships | Contractors and finishing companies | Explain the platform model and invite a discovery conversation | Do not promise lead volume or exclusive access |
| Customer education | Property owners and service requesters who opt in | Explain how to describe a request and evaluate a provider | No fabricated provider coverage or ratings |
| Product/service notices | Registered users where a verified account relationship exists | Necessary account or service updates | Keep separate from promotions |

## 2. Functional modules

1. **Audience registry:** provider/customer/contractor type, business or professional identity, source, source date, consent/permission basis, language, city/service category, lifecycle status, and suppression state.
2. **Segment builder:** service category, city, provider onboarding stage, contractor type, and user-selected interests. Avoid sensitive personal profiling.
3. **Campaign composer:** goal, segment, subject, preheader, body, CTA, sender, proposed schedule, and evidence for every service claim.
4. **Template library:** provider invitation, registration checklist, profile-completion reminder, contractor introduction, customer how-to guide, service update, and opt-in newsletter.
5. **Approval queue:** exact recipients/segment, content version, sender, timing, CTA, claims, and campaign cap for COO/founder review as applicable.
6. **Delivery and event adapter (future):** provider integration, rate limits, duplicate protection, delivery/bounce/complaint events, and suppression list.
7. **Reply triage:** interested, needs information, not relevant, wrong contact, opt-out, complaint, safety issue, legal issue, and human review.
8. **Reporting:** provider registrations, completed profiles, verified providers, qualified contractor conversations, customer education engagement, service-request conversion where measured, opt-outs, and complaints.

## 3. Campaign flow and permissions

`Eligible Contact → Source/Permission Check → Segment → Draft → Claims Review → COO/Founder Approval → Test → Limited Batch → Monitor → Report`

- Default is draft-only. A planning decision is not permission to send.
- External outreach requires explicit approval of the exact message, recipients, channel, offer/claim, timing, and batch scope.
- Provider acquisition messages must not promise jobs, earnings, acceptance, or response times.
- Do not send to contacts sourced from private groups or personal accounts without an appropriate lawful basis and permission.
- Every unsubscribe, objection, or do-not-contact request suppresses future promotional messages.
- No automatic follow-up after refusal or opt-out.

## 4. Suggested sequences

| Sequence | Trigger | Timing | Stop condition |
|---|---|---|---|
| Provider invitation | Qualified public professional contact | Initial email; one follow-up after 5–7 business days if eligible | Reply, refusal, bounce, or opt-out |
| Registration education | Provider explicitly requests information | Immediate requested information; one reminder only if requested | Registration complete or unsubscribe |
| Contractor introduction | Contractor lead verified | One introduction and one follow-up | Reply, refusal, or opt-out |
| Customer tips | Explicit newsletter opt-in | Monthly starting cadence, subject to disclosed preference | Unsubscribe or complaint |

## 5. Content guardrails

- Explain the actual marketplace model accurately; do not imply that San3a guarantees employment, work volume, income, workmanship, or provider availability.
- Verification steps may be described only as implemented and evidenced; distinguish planned checks from completed checks.
- Never fabricate reviews, provider counts, coverage areas, job volumes, or customer outcomes.
- Do not disclose customer requests or provider personal data in marketing messages.
- Avoid sending confidential project, identity, criminal-record, financial, or address data through promotional email.
- Include sender identification and an easy unsubscribe route in promotional campaigns.

## 6. KPIs

Track source-verified contacts, eligible/permissioned audience, delivery and hard-bounce rates, reply rate, qualified provider interest, completed registrations, profile completion, verified-provider progression, contractor conversations, customer engagement, unsubscribe and complaint rates. Report cohort sizes and time windows.

## 7. Acceptance checklist

- Permission/source is recorded and reviewable.
- Separate provider, contractor, and customer audiences.
- DNC and unsubscribe suppression works before send.
- No promises of jobs, income, quality, or service coverage.
- Campaign approvals are bound to exact content and audience.
- Test mode uses internal test recipients only.
- Delivery, bounce, complaint, reply, and opt-out events are auditable.

**Current implementation truth:** This is an operating specification only. It does not connect an email provider or activate automated marketing. San3a's existing repository procedures still prohibit external contact absent separate explicit authorization.
