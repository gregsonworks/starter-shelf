---
name: flight-finder
description: Search real flight fares, compare them by price, travel time and stops, and hand the user a ready-to-book shortlist with deep links. Use when someone asks to find, compare or book a flight, check fares between two airports, or find the cheapest day to fly. Never pays or enters card details; the human confirms checkout.
---

# flight-finder

Finds real fares from Google Flights (no API key, no account), ranks them, and produces a handoff the user can open and book. It does not book, pay, log in, or touch card details. The human does the last step.

## Setup (once)

    pip install fast-flights

Python 3.10 or newer. The script is `scripts/flight_search.py` in this skill's folder.

## Workflow

1. **Collect the trip.** You need origin, destination, departure date, and optionally a return date, passengers, cabin, and limits (max stops, time window, airlines). Ask only for what is missing. Convert city names to airport codes (a city with several airports, such as New York or London, is worth searching per airport). Dates must be today or later, written YYYY-MM-DD.
2. **Search.** Run:

        python3 scripts/flight_search.py ORIGIN DEST YYYY-MM-DD [--return YYYY-MM-DD] [--flex 2] [--max-stops 1] [--depart-after 8] [--depart-before 20] [--airlines Delta Southwest] [--adults 2] [--seat economy] [--hour-value 25] [--stop-penalty 40] [--json]

   - `--flex N` also searches N days either side (max 3) and prints the cheapest fare per day.
   - `--hour-value` is what an hour of travel time is worth to the user in dollars. `--stop-penalty` is the pain of one stop. Ask the user about these when they say things like "I hate layovers" or "I just want the cheapest". Cheapest-only means a low hour value and low stop penalty.
   - Exit codes: 0 ok, 1 a search failed after retries, 2 no flights matched.
3. **Read the result honestly.** The table is ranked by score (price + travel hours x hour value + stops x stop penalty). Tags mark best overall, cheapest and fastest. Look for traps before recommending: a cheap fare with a ten hour layover, a red eye, a different airport pair. Say so.
4. **Present a shortlist of two or three**, not the whole table: price, times (local), total duration, stops and layover length, airline. Say what was traded off (for example "$19 cheaper but 4 hours longer").
5. **Hand off.** For each pick give the deep links the script prints (Google Flights, Kayak, Skyscanner, and the airline site). The user opens one, re-selects the flight, and checks the final price there.
6. **Stop before checkout.** Never pay, never fill in card or passport details, never log in to an airline for the user. Tell the user to check baggage fees, fare class, passenger names and the final total before paying.

## Honest limits to tell the user

- Fares come from Google Flights page data and are a snapshot. The airline's checkout price is the one that counts.
- Round trips are searched as two one-way legs and a pair total is shown. A single round trip ticket can price differently, so open the Google Flights link for the round trip price.
- Deep links open a prefilled search, not a locked in itinerary. The user re-selects the flight.
- Baggage fees, seat fees and basic economy rules are not included in the price.
- This relies on a third party scraper (`fast-flights`). If Google changes its page, the script exits with a clear error. Say so and fall back to the deep links.

## Never

- Invent fares, airlines, times or links. Only report what the script printed.
- Claim a flight is booked, held or guaranteed.
- Ask the user to paste card details into the chat.
