# Government tender radar (daily ideas run, block c)

Added 31 Dec 2026. Etimad's own visitor pages show an image code (human check), so they are skipped (Shady's rule).
The same public tenders are listed, with no login and no human check, by a third-party aggregator:
`https://mnaqasat.daall.sa/today/YYYY-MM-DD` (one page per day, about 45 to 120 tenders) and
`https://mnaqasat.daall.sa/tender/<reference number>` (details: deadlines, document fee, expected award date,
works start date, local content mechanisms, mandatory-list items, similar past tenders and their winners).

Each run:
1. Fetch the pages of the days since the last run with Apify `apify--web-fetch` (formats `["text"]`, save to file).
   The web-fetch agent may be refused this host; Apify worked on 31 Dec.
2. `python3 ideas/tender_radar.py <saved files>` lists the tenders that fit PRODA (occasions and celebrations,
   Founding Day, Ramadan, Eid, national days, exhibitions and pavilions, framework agreements for exhibitions or events,
   sculptures and models, tents, furniture). Read each hit; drop the ones that are not PRODA work.
3. Open the detail page of every hit that PRODA could do and send Shady TWO short lists in the morning message
   (Shady, 31 Dec 2026: "الاتنين، اعرض عليا ونقرر سوا"; he decides each one with Claude):
   a. Open tenders: entity, what, closes on, document fee, expected award date, link.
   b. Awarded tenders (status «مُرسّاة», or the winners shown under similar tenders on a detail page): entity, what,
      winning company, works start date, link, so Shady can decide whether PRODA offers itself to the winner as its
      factory under the winner's name.
   Other closed ones only as a count. Until PRODA's legal status is ready (Shady: about a month from 31 Dec 2026),
   PRODA cannot bid itself, so say which open ones it could still reach only through a winning agency.
4. Never commit the tender list itself here: this repo is public (no lead lists). Counts only in `ideas/LOG.md`.

Do not buy documents, register, bid or contact any entity or agency without Shady's yes.
