"""Infographic for stc-corridors. Numbers are read from results/*.csv (the animated demo already exists: figures/demo_mixed_city.gif)."""
import os, sys, csv
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from media_kit import *
FIG = os.path.join(HERE, "..", "figures"); RES = os.path.join(HERE, "..", "results")


def rate(rows, **kw):
    r = [x for x in rows if all(x[k] == str(v) for k, v in kw.items())]
    return 100.0 * sum(int(x["collision_free"]) for x in r) / len(r)


def stats():
    sweep = list(csv.DictReader(open(os.path.join(RES, "loss_sweep.csv"))))
    meth = list(csv.DictReader(open(os.path.join(RES, "methods.csv"))))
    h12 = rate(sweep, scenario="mixed_city", horizon=12, loss=0.3)
    c2, c12 = rate(sweep, scenario="crossing", horizon=2, loss=0.3), rate(sweep, scenario="crossing", horizon=12, loss=0.3)
    stc = rate([m for m in meth if m["loss"] == "0.0"], scenario="mixed_city", mode="stc")
    rea = rate([m for m in meth if m["loss"] == "0.0"], scenario="mixed_city", mode="reactive")
    return [(f"{h12:.0f}%", "of mixed ground/air runs stayed collision-free at 30% packet loss with a 12-tick lookahead"),
            (f"{c2:.0f}% to {c12:.0f}%", "crossing scenario at 30% loss: collision-free rate rises from a 2-tick to a 12-tick lookahead"),
            (f"{rea:.0f}% vs {stc:.0f}%", "mixed city, no loss: reactive avoidance vs corridor negotiation, collision-free runs")]


infographic(os.path.join(FIG, "infographic.png"), kicker="stc-corridors  |  multi-agent coordination",
    title="Sixteen drones and ground vehicles share a street grid with no air-traffic controller, and a third of the radio messages vanish",
    story="Think of cyclists crossing a busy junction with no traffic light. Each rider glances ahead, calls out the few metres they are about to ride, and the lower-priority rider waits. "
          "If one call is missed, there are more calls coming before the paths actually cross. This project asks how far ahead each agent should call, and what that costs in waiting time and radio traffic.",
    steps=[("Plan alone", "Every agent finds its own route through space and time, treating others' announced corridors as walls."),
           ("Announce the corridor", "It broadcasts the next H moves. Neighbours keep the newest corridor they hear from each agent."),
           ("Yield on conflict", "If a higher-priority corridor overlaps, the lower-priority agent waits or re-plans before moving.")],
    stats=stats(),
    caveat="A discrete grid with perfect localisation and no vehicle dynamics. Priorities are fixed, and in the hard single-lane corridor about one run in six still deadlocks even without packet loss. "
           "Loss is independent per link; real radio loss is bursty. Up to 16 agents; larger fleets are untested.",
    accent="indigo", repo="github.com/olamida/stc-corridors")
