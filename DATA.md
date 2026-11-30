# The data

Three CSV files about the **event pages** of newinjaipur.com (every URL under
`/jaipur/events`), covering **2026-08-29 to 2026-11-27**. Search Console days follow Pacific
time and Analytics days follow the site's own time zone, so the same date can
cover slightly different hours in the two sources.

## gsc-events.csv: Google Search Console

How the event pages show up in Google search. One row per day, search query,
page and device.

| Column | Meaning |
|:---|:---|
| `date` | Day of the search |
| `query` | What the person searched for |
| `page` | The event page Google showed |
| `device` | `MOBILE`, `DESKTOP` or `TABLET` |
| `clicks` | Times someone clicked through to the page |
| `impressions` | Times the page appeared in results |
| `ctr` | Clicks divided by impressions, for that row |
| `position` | Average ranking position in results (1 is the top) |

Google leaves out very rare searches to protect privacy, so these rows do not
add up to all the clicks the pages got.

## ga-event-pages.csv: Google Analytics, visits

What happened once people arrived. One row per day, page, device and traffic
source.

| Column | Meaning |
|:---|:---|
| `date` | Day of the visit |
| `pagePath` | The page, without the domain |
| `deviceCategory` | `mobile`, `desktop` or `tablet` |
| `sessionDefaultChannelGroup` | Where the visit came from (Organic Search, Direct, Organic Social...) |
| `screenPageViews` | Page views |
| `sessions` | Visits |
| `engagedSessions` | Visits that lasted over 10 seconds, viewed 2+ pages, or triggered a key event |
| `userEngagementDuration` | Total seconds people actively spent on the page |

## ga-event-actions.csv: Google Analytics, actions

What people did on the pages. One row per day, page, device and action.

| Column | Meaning |
|:---|:---|
| `date` | Day of the action |
| `pagePath` | The page, without the domain |
| `deviceCategory` | `mobile`, `desktop` or `tablet` |
| `eventName` | The action (see below) |
| `eventCount` | How many times it happened |

The actions that matter most:

| `eventName` | What it is |
|:---|:---|
| `ticket_click` | **Clicked the button to book tickets.** This is the one we want more of. |
| `whatsapp_join` | Clicked to join the site's WhatsApp group |
| `add_to_calendar` | Added the event to their calendar |
| `share` | Shared the page |
| `scroll` | Scrolled to 90% of the page |
| `click` | Clicked a link to another website |
| `page_view`, `session_start`, `first_visit`, `user_engagement` | Recorded automatically by Google Analytics |
