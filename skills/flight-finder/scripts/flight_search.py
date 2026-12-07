#!/usr/bin/env python3
"""flight-finder: search real fares, rank them, print a ready-to-book handoff.

Data source: Google Flights, read through the open source `fast-flights`
package. No API key and no account. Nothing here pays for anything or types
card details. It ends at links a human opens to confirm checkout.

    python3 scripts/flight_search.py PHX LAX 2027-01-20
    python3 scripts/flight_search.py PHX SEA 2027-01-20 --return 2027-01-25 --max-stops 1
    python3 scripts/flight_search.py PHX LAX 2027-01-20 --flex 2 --json
"""
import argparse
import datetime as dt
import json
import sys
import time
import urllib.parse

try:
    from fast_flights import FlightQuery, Passengers, create_query, get_flights
except ImportError:  # pragma: no cover
    sys.stderr.write("Missing dependency. Run: pip install fast-flights\n")
    sys.exit(3)

AIRLINE_SITES = {
    "Southwest": "https://www.southwest.com/air/booking/",
    "Delta": "https://www.delta.com/",
    "United": "https://www.united.com/",
    "American": "https://www.aa.com/",
    "Alaska": "https://www.alaskaair.com/",
    "JetBlue": "https://www.jetblue.com/booking/flights",
    "Frontier": "https://www.flyfrontier.com/",
    "Spirit": "https://www.spirit.com/",
    "Allegiant": "https://www.allegiantair.com/",
}


# ---------------------------------------------------------------- parsing

def _dt(sd):
    y, m, d = sd.date
    h, mi = sd.time
    return dt.datetime(y, m, d, h, mi)


def normalize(raw):
    """Turn one fast-flights result into a plain dict with computed totals."""
    segs = raw.flights
    seg_minutes = sum(s.duration for s in segs)
    layovers = []
    for a, b in zip(segs, segs[1:]):
        # Same airport, so both clocks are the same local time zone.
        layovers.append(int((_dt(b.departure) - _dt(a.arrival)).total_seconds() // 60))
    total = seg_minutes + sum(layovers)
    return {
        "price": raw.price,
        "airlines": list(raw.airlines),
        "stops": len(segs) - 1,
        "via": [s.to_airport.code for s in segs[:-1]],
        "depart": _dt(segs[0].departure).strftime("%Y-%m-%d %H:%M"),
        "arrive": _dt(segs[-1].arrival).strftime("%Y-%m-%d %H:%M"),
        "depart_hour": segs[0].departure.time[0],
        "duration_min": total,
        "layover_min": layovers,
        "from": segs[0].from_airport.code,
        "to": segs[-1].to_airport.code,
        "segments": [
            {
                "from": s.from_airport.code,
                "to": s.to_airport.code,
                "depart": _dt(s.departure).strftime("%H:%M"),
                "arrive": _dt(s.arrival).strftime("%H:%M"),
                "minutes": s.duration,
                "aircraft": s.plane_type,
            }
            for s in segs
        ],
    }


# ---------------------------------------------------------------- search

def search_day(origin, dest, date, args):
    q = create_query(
        flights=[
            FlightQuery(
                date=date,
                from_airport=origin,
                to_airport=dest,
                max_stops=args.max_stops,
                earliest_departure_hour=args.depart_after,
                latest_departure_hour=args.depart_before,
            )
        ],
        seat=args.seat,
        trip="one-way",
        passengers=Passengers(adults=args.adults),
        currency=args.currency,
    )
    res = None
    for attempt in range(3):  # the upstream page is occasionally empty; retry before giving up
        try:
            res = get_flights(q)
            break
        except Exception as e:
            if attempt == 2:
                raise RuntimeError(f"Google Flights returned no usable page after 3 tries ({type(e).__name__})") from e
            time.sleep(1.5 * (attempt + 1))
    out = [normalize(r) for r in res]
    for o in out:
        o["date"] = date
    return out


def filter_airlines(opts, wanted):
    if not wanted:
        return opts
    w = [x.lower() for x in wanted]
    return [o for o in opts if any(a.lower() in w for a in o["airlines"])]


# ---------------------------------------------------------------- ranking

def rank(opts, hour_value, stop_penalty):
    """Score = price + hours * hour_value + stops * stop_penalty. Lower wins."""
    for o in opts:
        o["score"] = round(
            o["price"] + (o["duration_min"] / 60.0) * hour_value + o["stops"] * stop_penalty, 1
        )
    ranked = sorted(opts, key=lambda o: (o["score"], o["price"]))
    if not ranked:
        return ranked
    cheapest = min(opts, key=lambda o: (o["price"], o["duration_min"]))
    fastest = min(opts, key=lambda o: (o["duration_min"], o["price"]))
    for o in ranked:
        o["tags"] = []
    ranked[0]["tags"].append("best overall")
    cheapest["tags"].append("cheapest")
    fastest["tags"].append("fastest")
    return ranked


# ---------------------------------------------------------------- links

def links(origin, dest, date, o=None, ret=None, adults=1, currency="USD"):
    phrase = f"Flights to {dest} from {origin} on {date}"
    phrase += f" through {ret} " if ret else " one way"
    google = "https://www.google.com/travel/flights?" + urllib.parse.urlencode(
        {"q": phrase.strip(), "curr": currency}, quote_via=urllib.parse.quote
    )
    ymd = date
    kayak = f"https://www.kayak.com/flights/{origin}-{dest}/{ymd}" + (f"/{ret}" if ret else "") + f"/{adults}adults"
    sky_d = dt.date.fromisoformat(date).strftime("%y%m%d")
    sky = f"https://www.skyscanner.com/transport/flights/{origin.lower()}/{dest.lower()}/{sky_d}/"
    if ret:
        sky += dt.date.fromisoformat(ret).strftime("%y%m%d") + "/"
    out = {"Google Flights": google, "Kayak": kayak, "Skyscanner": sky}
    if o:
        for a in o["airlines"]:
            if a in AIRLINE_SITES:
                out[f"{a} (airline site)"] = AIRLINE_SITES[a]
    return out


# ---------------------------------------------------------------- output

def hm(minutes):
    return f"{minutes // 60}h{minutes % 60:02d}"


def line(o):
    via = ("via " + ",".join(o["via"])) if o["via"] else "nonstop"
    return (
        f"{o['depart'][11:]} -> {o['arrive'][11:]}  {hm(o['duration_min']):>6}  "
        f"{via:<12} {'/'.join(o['airlines'])}"
    )


def print_table(title, ranked, top, cur):
    print(f"\n{title}")
    print("=" * len(title))
    if not ranked:
        print("No flights matched. Loosen the filters or try another date.")
        return
    print(f"{'#':<3}{'price':>8}  {'date':<6}{'times (local)':<17}{'total':>7}  {'route':<12} airline    tags")
    shown = ranked[:top] + [o for o in ranked[top:] if o["tags"]]
    for i, o in enumerate(shown, 1):
        via = ("via " + ",".join(o["via"])) if o["via"] else "nonstop"
        tags = ", ".join(o["tags"])
        print(
            f"{i:<3}{cur} {o['price']:>5}  {o['date'][5:]:<6}{o['depart'][11:]} -> {o['arrive'][11:]}  {hm(o['duration_min']):>6}  "
            f"{via:<12} {'/'.join(o['airlines'])}  {tags}"
        )


def pick_set(ranked, n=3):
    """Best overall, cheapest and fastest first (deduped), then fill from the ranking."""
    picks = []
    for o in ranked:
        if o["tags"] and o not in picks:
            picks.append(o)
    for o in ranked:
        if len(picks) >= n:
            break
        if o not in picks:
            picks.append(o)
    return picks[: max(n, len([o for o in ranked if o["tags"]]))]


def handoff(origin, dest, date, ranked, args, ret=None):
    print(f"\nHANDOFF {origin} -> {dest} on {date}")
    print("-" * 40)
    print("Fares are what Google Flights showed at search time. They can change, and the")
    print("airline's checkout is the only price that counts. Nothing was booked or paid.")
    for i, o in enumerate(pick_set(ranked), 1):
        print(f"\nPick {i} ({', '.join(o['tags']) or 'runner up'}): {args.currency} {o['price']}")
        stops = ("nonstop" if not o["stops"] else f"{o['stops']} stop(s) via {','.join(o['via'])}")
        print(f"  {o['depart']} -> {o['arrive']} local, {hm(o['duration_min'])} total, {stops}")
        for s in o["segments"]:
            print(f"    {s['from']} {s['depart']} -> {s['to']} {s['arrive']}  {s['aircraft']}")
        if o["layover_min"]:
            print("    layovers: " + ", ".join(hm(m) for m in o["layover_min"]))
        for name, url in links(origin, dest, o['date'], o, ret, args.adults, args.currency).items():
            print(f"  {name}: {url}")
    print("\nYou confirm and pay at the airline or booking site. Check baggage, fare class,")
    print("passenger names and the final total before you enter any payment details.")


def main(argv=None):
    p = argparse.ArgumentParser(description="Search, rank and hand off real flight fares.")
    p.add_argument("origin", help="origin airport code, e.g. PHX")
    p.add_argument("dest", help="destination airport code, e.g. LAX")
    p.add_argument("date", help="departure date YYYY-MM-DD")
    p.add_argument("--return", dest="ret", help="return date YYYY-MM-DD (searched as a second one-way leg)")
    p.add_argument("--flex", type=int, default=0, help="also search +/- N days around each date (max 3)")
    p.add_argument("--adults", type=int, default=1)
    p.add_argument("--seat", default="economy", choices=["economy", "premium-economy", "business", "first"])
    p.add_argument("--currency", default="USD")
    p.add_argument("--max-stops", type=int, default=None, help="0 for nonstop only")
    p.add_argument("--depart-after", type=int, default=None, help="earliest departure hour, 0 to 23, local")
    p.add_argument("--depart-before", type=int, default=None, help="latest departure hour, 0 to 23, local")
    p.add_argument("--airlines", nargs="*", help="keep only these airline names, e.g. Delta Southwest")
    p.add_argument("--hour-value", type=float, default=25.0, help="how many dollars an hour of travel time is worth to you")
    p.add_argument("--stop-penalty", type=float, default=40.0, help="dollars of pain per stop")
    p.add_argument("--top", type=int, default=8)
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = p.parse_args(argv)

    args.origin, args.dest = args.origin.upper(), args.dest.upper()
    for d in [args.date] + ([args.ret] if args.ret else []):
        try:
            dt.date.fromisoformat(d)
        except ValueError:
            p.error(f"bad date {d}, use YYYY-MM-DD")
    if args.date < dt.date.today().isoformat():
        p.error("departure date is in the past")
    if args.ret and args.ret < args.date:
        p.error("return date is before departure date")
    args.flex = max(0, min(3, args.flex))

    legs = [(args.origin, args.dest, args.date)]
    if args.ret:
        legs.append((args.dest, args.origin, args.ret))

    report = {"query": vars(args).copy(), "legs": [], "fetched_at": dt.datetime.now().isoformat(timespec="seconds")}
    errors = 0
    for (o, d, date) in legs:
        base = dt.date.fromisoformat(date)
        days = [(base + dt.timedelta(days=k)).isoformat() for k in range(-args.flex, args.flex + 1)]
        days = [x for x in days if x >= dt.date.today().isoformat()]
        all_opts, by_day = [], {}
        for day in days:
            try:
                opts = filter_airlines(search_day(o, d, day, args), args.airlines)
            except Exception as e:  # network, parse, or no results
                sys.stderr.write(f"search {o}-{d} {day} failed: {type(e).__name__}: {e}\n")
                errors += 1
                continue
            if opts:
                by_day[day] = min(x["price"] for x in opts)
            all_opts += opts
            if len(days) > 1:
                time.sleep(1.0)
        ranked = rank(all_opts, args.hour_value, args.stop_penalty)
        report["legs"].append({"from": o, "to": d, "date": date, "by_day_cheapest": by_day, "ranked": ranked})

    if args.ret and all(l["ranked"] for l in report["legs"]):
        a = min(x["price"] for x in report["legs"][0]["ranked"])
        b = min(x["price"] for x in report["legs"][1]["ranked"])
        report["cheapest_pair_total"] = a + b
        report["note"] = "Pair total is two one-way fares. A single round trip ticket can price differently; check the Google Flights link."

    if args.json:
        json.dump(report, sys.stdout, indent=2)
        print()
    else:
        for leg in report["legs"]:
            title = f"{leg['from']} -> {leg['to']}  {leg['date']}  ({args.adults} adult, {args.seat})"
            print_table(title, leg["ranked"], args.top, args.currency)
            if len(leg["by_day_cheapest"]) > 1:
                print("\nCheapest fare by day: " + ", ".join(f"{k[5:]} {args.currency} {v}" for k, v in sorted(leg["by_day_cheapest"].items())))
            if leg["ranked"]:
                handoff(leg["from"], leg["to"], leg["date"], leg["ranked"], args, args.ret if leg is report["legs"][0] and args.ret else None)
        if "cheapest_pair_total" in report:
            print(f"\nCheapest pair of one-ways: {args.currency} {report['cheapest_pair_total']}. {report['note']}")
    return 0 if all(l["ranked"] for l in report["legs"]) else (2 if errors == 0 else 1)


if __name__ == "__main__":
    sys.exit(main())
