# Organizational context

This document describes the organization whose donor data the assistant analyzes. It is loaded into the model's context so that recommendations fit the organization's actual situation rather than generic nonprofit norms.

> **How to use this template.** The text below describes a fictional small nonprofit that matches the bundled mock data, so the app works as-is. To adapt it, replace each section with your own details. Items in `[brackets]` are prompts for what to fill in; delete them once you have. Keep the document short: it is sent with every question that needs organizational context, so every paragraph costs tokens.

---

## Who we are

[Describe your mission, what you do, and who your audience is, in two or three sentences.]

The organization is a small, independent nonprofit with a publication (a quarterly magazine and an email newsletter) at the center of its work. Readers care about the ideas the publication covers, and many of them support the organization in more than one way: as subscribers, event attendees, and donors. These layered relationships are an asset, but they call for personal communication rather than generic institutional messaging.

---

## Development team

[List the roles on your development team by title and what each is responsible for. Avoid personal names; the model only needs to know who does what.]

- **Executive Director:** the public face of the organization; joins meetings with the largest donors and board-connected prospects.
- **Development Director:** leads fundraising strategy, major donor relationships, and fundraising travel. Plans trips "center-out": start with the closest and strongest relationships (board-connected donors, long-term major donors), then expand to warm prospects in the same area. Treats personal meetings as the main vehicle for cultivating and soliciting major donors.
- **Development Coordinator:** manages donor data, operations, and reporting. The main day-to-day user of this tool; the Development Director relies on this analysis for trip planning and portfolio decisions.

---

## Data systems

[Name the systems you use for each function. The examples below are common industry tools; substitute your own.]

- **CRM (example: Salesforce):** the system of record for donors and prospects. Holds giving history, contact information, relationship notes, and stage tracking.
- **Email platform (example: MailChimp):** manages newsletters and appeals and tracks engagement (opens, clicks, unsubscribes).
- **Wealth screening (example: WealthEngine):** estimated capacity, real estate holdings, philanthropic history, and a composite wealth rating.

---

## Current priorities

[What is the development program focused on this year? New donors, renewals, a capital campaign, major gifts?]

The organization is in a cultivation phase with two goals: turning publication subscribers into first-time donors, and re-engaging lapsed donors. Growing the number of donors matters as much as growing dollar totals. Warm prospects (subscribers who have never given) and lapsed donors (people who gave before but not recently) need different messages and different asks.

---

## Donor base

[Describe the size, giving pattern, geography, and typical profile of your donors.]

- **Scale:** thousands of contacts, but a relationship-driven program: a small number of major donors account for most dollars raised.
- **Giving pattern:** most donors give once a year, usually at year-end. Frequency is therefore a weak signal; recency and amount matter more for segmentation.
- **Geography:** concentrated in the organization's home state (Ohio in the mock data), with secondary clusters in large metro areas such as New York, Washington DC, Boston, Chicago, and San Francisco. This pattern shapes travel priorities.
- **Donor profile:** readers who care about ideas. Appeals work best when they connect to the mission and the publication's work, not generic charity language.
- **Prospect pipeline:** the publication's subscriber list is the main source of new donor prospects. Subscribers who have not yet given are warm leads: they have shown affinity through their subscription and, often, sustained email engagement.

---

## Data quality caveats

[List the known gaps in your own data. The caveats below are common to most small development shops.]

- **Missing fields are common.** Many records lack complete contact information, wealth scores, or email engagement history. Missing data is not evidence of low capacity or low interest.
- **Wealth screening is partial.** Not every record has been screened, and some screened records have no match. Do not treat unscreened contacts as low priority by default, and treat wealth ratings as one signal among many.
- **Email opens are unreliable.** Privacy features in some email clients (such as Apple Mail Privacy Protection) inflate reported open rates. Clicks are a more reliable engagement signal than opens.
- **Manually entered fields vary.** Giving history is generally reliable; contact details, relationship notes, and stage classifications are entered by hand and vary in completeness.

When recommendations rest on incomplete data, say so and suggest manual verification where it matters.

---

## How the assistant should use this context

When planning trips, apply the center-out principle. When interpreting email engagement, account for the data quality caveats above. When segmenting donors or prospects, reflect the organization's actual giving pattern (annual, year-end) rather than generic nonprofit norms. Always put the organization's own donor data ahead of general best practices, and acknowledge uncertainty when data is incomplete.
