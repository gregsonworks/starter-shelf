"""Offline tests for the pure logic (parsing math, ranking, links, filters).
The fixtures below are hand built on purpose: they test the arithmetic, they are
not sample fares. Real fares come from `scripts/flight_search.py` (see README)."""
import os, sys, types, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import flight_search as fs
from fast_flights.model import Airport, SimpleDatetime, SingleFlight, CarbonEmission, Flights


def seg(a, b, d, t1, t2, mins):
    return SingleFlight(Airport(a, a), Airport(b, b), SimpleDatetime(d[0], t1), SimpleDatetime(d[1], t2), mins, "Test")


def fl(price, segs, airline="Delta"):
    return Flights("X", price, [airline], segs, CarbonEmission(1, 1))


class T(unittest.TestCase):
    def test_nonstop(self):
        o = fs.normalize(fl(100, [seg("PHX", "LAX", ((2027, 1, 20),) * 2, (7, 0), (7, 42), 102)]))
        self.assertEqual((o["stops"], o["duration_min"], o["via"]), (0, 102, []))

    def test_layover_math(self):
        d = (2027, 1, 20)
        a = seg("PHX", "DEN", (d, d), (6, 0), (9, 0), 120)
        b = seg("DEN", "JFK", (d, d), (10, 30), (15, 0), 210)
        o = fs.normalize(fl(200, [a, b]))
        self.assertEqual(o["layover_min"], [90])
        self.assertEqual(o["duration_min"], 120 + 210 + 90)
        self.assertEqual(o["via"], ["DEN"])

    def test_overnight_layover(self):
        a = seg("PHX", "LAS", ((2027, 1, 21),) * 2, (21, 1), (21, 15), 74)
        b = seg("LAS", "SEA", ((2027, 1, 22),) * 2, (8, 0), (10, 53), 173)
        self.assertEqual(fs.normalize(fl(98, [a, b]))["layover_min"], [645])

    def test_rank_prefers_cheap_and_short(self):
        d = (2027, 1, 20)
        cheap_long = fs.normalize(fl(90, [seg("A", "B", (d, d), (6, 0), (9, 0), 180), seg("B", "C", (d, d), (20, 0), (22, 0), 120)]))
        fast = fs.normalize(fl(120, [seg("A", "C", (d, d), (6, 0), (8, 0), 120)]))
        for o in (cheap_long, fast):
            o["date"] = "2027-01-20"
        r = fs.rank([cheap_long, fast], 25, 40)
        self.assertEqual(r[0]["price"], 120)
        self.assertIn("cheapest", cheap_long["tags"])
        self.assertIn("fastest", fast["tags"])

    def test_rank_empty(self):
        self.assertEqual(fs.rank([], 25, 40), [])

    def test_links(self):
        l = fs.links("PHX", "LAX", "2027-01-20")
        self.assertIn("PHX-LAX/2027-01-20", l["Kayak"])
        self.assertIn("/phx/lax/270120/", l["Skyscanner"])
        self.assertIn("Flights%20to%20LAX%20from%20PHX", l["Google Flights"])

    def test_airline_filter(self):
        opts = [{"airlines": ["Delta"]}, {"airlines": ["Southwest"]}]
        self.assertEqual(len(fs.filter_airlines(opts, ["delta"])), 1)
        self.assertEqual(len(fs.filter_airlines(opts, None)), 2)

    def test_no_payment_code(self):
        src = open(os.path.join(os.path.dirname(__file__), "..", "scripts", "flight_search.py")).read().lower()
        for bad in ("card_number", "cvv", "checkout(", "purchase("):
            self.assertNotIn(bad, src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
