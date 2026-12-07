# flight-finder

An agent skill that searches real flight fares, ranks them, and hands you a shortlist with links to book. It never pays for anything and never touches card details. You confirm checkout.

Someone on X asked "Is there a skill to book flights?" This is our answer. It finds and compares. You book.

Built by GregsonWorks, a capability company. We use AI to empower people and agents.

## What it does

- Searches Google Flights fares for a route and date. No API key, no account.
- Ranks every option by one score: price, plus travel hours at a rate you set, plus a penalty per stop.
- Tags the best overall, the cheapest and the fastest, so a cheap ten hour layover does not hide as the winner.
- Searches a few days either side (`--flex`) and shows the cheapest fare per day.
- Handles round trips as two one way legs, with filters for stops, departure window and airline.
- Prints a handoff for each pick: times, segments, layovers, and prefilled links to Google Flights, Kayak, Skyscanner and the airline site.

## What it does not do

- It does not book, pay, hold a seat, log in to an airline, or enter passenger or card details.
- It does not include bag fees, seat fees or basic economy rules in the price.
- It does not guarantee a fare. The price at the airline's checkout is the one that counts.

## Install

Needs Python 3.10 or newer.

    pip install fast-flights

This skill lives in the starter shelf at `skills/flight-finder/`, with `SKILL.md` and `scripts/`.

Claude Code, from a clone of this repo:

    git clone https://github.com/gregsonworks/starter-shelf
    cp -R starter-shelf/skills/flight-finder ~/.claude/skills/flight-finder

Codex and other agents that read a skills folder or AGENTS.md: copy `skills/flight-finder` into your agent's skills directory, or point the agent at this folder's `SKILL.md`. The workflow in `SKILL.md` is plain text, so any agent that can run a shell command can follow it.

Then ask your agent: "Find me the best flight from PHX to LAX on 2027-01-20."

## Use the script directly

    python3 scripts/flight_search.py PHX LAX 2027-01-20
    python3 scripts/flight_search.py PHX SEA 2027-01-20 --return 2027-01-25 --max-stops 1
    python3 scripts/flight_search.py PHX JFK 2027-02-10 --flex 2 --max-stops 1
    python3 scripts/flight_search.py PHX LAX 2027-01-20 --airlines Delta Southwest --json

Options: `--return`, `--flex N` (max 3), `--adults`, `--seat`, `--currency`, `--max-stops`, `--depart-after`, `--depart-before`, `--airlines`, `--hour-value` (dollars per travel hour, default 25), `--stop-penalty` (dollars per stop, default 40), `--top`, `--json`.

Exit codes: 0 ok, 1 a search failed after three tries, 2 no flights matched.

## Real example

Run on Dec 7, 2026 at about 8:00 AM Phoenix time. This is the real output, trimmed after the first pick. The tool runs live, so your numbers will differ.

    $ python3 scripts/flight_search.py PHX LAX 2027-01-20 --top 5

    PHX -> LAX  2027-01-20  (1 adult, economy)
    ==========================================
    #     price  date  times (local)      total  route        airline    tags
    1  USD    79  01-20 16:55 -> 17:20    1h25  nonstop      Southwest  best overall, cheapest, fastest
    2  USD    79  01-20 07:05 -> 07:35    1h30  nonstop      Southwest  
    3  USD    79  01-20 09:00 -> 09:30    1h30  nonstop      Southwest  
    4  USD    79  01-20 19:25 -> 19:55    1h30  nonstop      Southwest  
    5  USD    79  01-20 08:30 -> 09:07    1h37  nonstop      United  

    HANDOFF PHX -> LAX on 2027-01-20
    ----------------------------------------
    Fares are what Google Flights showed at search time. They can change, and the
    airline's checkout is the only price that counts. Nothing was booked or paid.

    Pick 1 (best overall, cheapest, fastest): USD 79
      2027-01-20 16:55 -> 2027-01-20 17:20 local, 1h25 total, nonstop
        PHX 16:55 -> LAX 17:20  Boeing 737MAX 8 Passenger
      Google Flights: https://www.google.com/travel/flights?q=Flights%20to%20LAX%20from%20PHX%20on%202027-01-20%20one%20way&curr=USD
      Kayak: https://www.kayak.com/flights/PHX-LAX/2027-01-20/1adults
      Skyscanner: https://www.skyscanner.com/transport/flights/phx/lax/270120/
      Southwest (airline site): https://www.southwest.com/air/booking/

A flex search with a one stop limit, same day, trimmed to the table:

    $ python3 scripts/flight_search.py PHX JFK 2027-02-10 --flex 2 --max-stops 1 --top 4

    PHX -> JFK  2027-02-10  (1 adult, economy)
    ==========================================
    #     price  date  times (local)      total  route        airline    tags
    1  USD   184  02-09 23:59 -> 06:34    4h35  nonstop      JetBlue  best overall, fastest
    2  USD   184  02-10 23:59 -> 06:34    4h35  nonstop      JetBlue  
    3  USD   184  02-11 23:59 -> 06:34    4h35  nonstop      JetBlue  
    4  USD   184  02-12 23:59 -> 06:34    4h35  nonstop      JetBlue  
    5  USD   166  02-09 12:20 -> 22:18    7h58  via SAN      Alaska  cheapest

    Cheapest fare by day: 02-08 USD 174, 02-09 USD 166, 02-10 USD 166, 02-11 USD 184, 02-12 USD 184

Look at the tags in the second run. The cheapest fare saves $18 but takes 7h58 with a stop, against 4h35 nonstop. That trade is yours to make, and the ranking shows it instead of hiding it.

## Tests

    python3 tests/test_flight_search.py

The unit tests cover the layover math, overnight layovers, ranking, links and filters using hand built fixtures. They also check that the script contains no payment code. A live search is the smoke test: run one of the commands above.

## Honest limits

- Fares come from Google Flights page data through the open source `fast-flights` package. It is a scraper. If Google changes its page, searches can fail until the package updates. The script retries three times and then says so.
- A fare is a snapshot. It can change before you book.
- Round trips are searched as two one way legs and a pair total is shown. A single round trip ticket can price differently, so check the Google Flights link for that.
- Deep links open a prefilled search. They do not lock in the itinerary, so you re-select the flight.
- Layovers are computed from the listed times. Terminal changes, visa rules and minimum connection times are your call.
- Airline site links go to the airline's booking home page, since airlines do not publish stable deep links.

## License

MIT. See LICENSE.

Part of what GregsonWorks builds and gives away: https://github.com/gregsonworks
