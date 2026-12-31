"""Educational F1 race-strategy simulator. All model parameters are illustrative."""
from itertools import combinations, product

TYRES = {"soft": (0.00, 0.120), "medium": (0.50, 0.070), "hard": (1.00, 0.040)}

def race_time(stints, base=90.0, pit_loss=22.0, safety_car=False, safety_car_pit_loss=12.0):
    if not stints or any(c not in TYRES or not isinstance(n, int) or n <= 0 for c,n in stints):
        raise ValueError("A strategy needs positive integer stints using known compounds")
    total = 0.0
    for compound, laps in stints:
        offset, wear = TYRES[compound]
        total += sum(base + offset + wear * age for age in range(laps))
    stops = len(stints) - 1
    return total + (safety_car_pit_loss if safety_car else pit_loss) * stops

def validate_plan(plan, race_laps, min_stint=8, require_two_compounds=True):
    if not plan or any(c not in TYRES or not isinstance(n, int) or n < min_stint for c,n in plan):
        return False
    return sum(n for _,n in plan) == race_laps and (not require_two_compounds or len({c for c,_ in plan}) >= 2)

def best_strategies(laps=57, max_stops=2, min_stint=8, top=5, pit_loss=22.0, safety_car=False, safety_car_pit_loss=12.0):
    """Enumerate feasible one/two-stop plans; return (seconds, plan) sorted fastest first."""
    if laps < min_stint * 2 or max_stops < 1 or min_stint < 1 or top < 1:
        raise ValueError("Race length, stint length, stops and top must be positive and feasible")
    out=[]
    for stops in range(1, max_stops+1):
        for cuts in combinations(range(min_stint, laps-min_stint+1), stops):
            edges=(0,*cuts,laps)
            lengths=[b-a for a,b in zip(edges,edges[1:])]
            if min(lengths)<min_stint: continue
            for comps in product(TYRES, repeat=stops+1):
                plan=list(zip(comps,lengths))
                if len(set(comps))<2: continue
                seconds=race_time(plan,pit_loss=pit_loss,safety_car=safety_car,safety_car_pit_loss=safety_car_pit_loss)
                out.append((seconds,plan))
    return sorted(out,key=lambda x:(x[0],len(x[1])))[:top]
