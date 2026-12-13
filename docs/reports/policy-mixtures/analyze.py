"""Aggregate paired blocks and marginalize the checkpoint draw for each hand."""
import csv
from itertools import combinations
from pathlib import Path
import sys

import numpy as np

from run import SEEDS

PILOT = Path(__file__).parent.parent/"six-max-review/pilot"
ARMS = ("original", "fixed", "band")
FIELDS = ("adv1375", "net1")
MOVES = ("fold", "call", "min", "pot")
PAIRS = list(combinations(range(52), 2))
N = 4096


def save(path, rows):
    with path.open("x") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(float(v), 7) if isinstance(v, float) else v for k,v in row.items()})


def weights(seed, arm):
    def series(file, key, column):
        with (PILOT/file).open() as f:
            data = [x for x in csv.DictReader(f) if x["arm"] == arm and int(x["seed"]) == seed]
        assert [int(r[key]) for r in data] == list(range(1, 25))
        return np.array([int(r[column]) for r in data])

    t = np.arange(1,25)
    mass = series("opening.csv", "update", "weight")
    assert (t*series("opening.csv", "update", "rows") == mass).all()
    starts = series("training.csv", "t", "starts")
    w = dict(history=mass, linear=t, starts=t*starts, recent=mass*(t > 18))
    return {k: v/v.sum() for k,v in w.items()}


def read(folder):
    c = np.loadtxt(folder/"cards.csv", delimiter=",")
    np.testing.assert_array_equal(c[:,:2], PAIRS)
    probs = c[:,2:].reshape(1326,80,6)
    assert (probs >= 0).all() and not probs[:,:,[1,5]].any()
    np.testing.assert_allclose(probs.sum(2), 1)
    probs = probs[:,:,[0,2,3,4]]
    np.testing.assert_allclose(probs[:,2::26], .25)
    # Each field has six positions and one forced-action row per block.
    raw = np.fromstring((folder/"games.csv").read_text().replace("\n",",").rstrip(","),
                        sep=",", dtype=np.int32).reshape(N,2,6*243+13)
    games = raw[:,:,:-13].reshape(N,2,6,243)
    forced = raw[:,:,-13:]
    for a in (games,forced[:,:,None,:]):
        assert (a[:,:,:,0] == np.arange(N)[:,None,None]).all()
        assert (a[:,:,:,1] == np.arange(2)[None,:,None]).all()
    assert (games[:,:,:,2] == np.arange(6)).all()
    assert (forced[:,:,2] == 6).all() and (forced[:,:,5::2] == [0,2,3,4]).all()
    np.testing.assert_array_equal(forced[:,0,3:5],forced[:,1,3:5])
    values = forced[:,:,6::2]
    assert not values[:,:,0].any()
    indexes = {pair: j for j,pair in enumerate(PAIRS)}
    selected = np.array([indexes[tuple(pair)] for pair in forced[:,0,3:5]])
    seat = games[:,:,:,3:].reshape(N,2,6,80,3)
    assert not seat[:,:,:,0,1:].any()
    assert (seat[...,1] >= seat[...,2]).all()
    # First entry is shared. A limp may be followed by a raise in just one field.
    np.testing.assert_array_equal(seat[:,0,3,:,1],seat[:,1,3,:,1])
    # Reference must realize the same opening label across both fields and match
    # its forced branch exactly (including the downstream seat RNG offset).
    same = (values == seat[:,:,3,1,0,None]).all(1)
    same[:,0] &= seat[:,0,3,1,1] == 0
    same[:,1:] &= seat[:,0,3,1,1,None] == 1
    same[:,2:] &= seat[:,:,3,1,2].all(1)[:,None]
    assert same.any(1).all()
    for j in (28,54):
        np.testing.assert_array_equal(seat[:,:,:,2],seat[:,:,:,j])
    return probs,seat.mean(2),values,selected


def groups():
    lo, hi = np.array(PAIRS).T
    pair = lo//4 == hi//4
    suited = lo%4 == hi%4
    premium = (pair & (hi//4 >= 10)) | ((hi//4 == 12) & (lo//4 == 11))
    return {"all": hi>=0, "QQ+_AK": premium, "other_pair": pair & ~premium,
            "other_suited": suited & ~premium, "other_offsuit": ~pair & ~suited & ~premium}


def estimate(x):
    means = x.mean(axis=1)
    errors = x.std(axis=1,ddof=1)/np.sqrt(N)
    mu = means.mean()
    se = np.linalg.norm(errors)/3
    return dict(mean=mu, se=se, sd=means.std(ddof=1),
                **{f"seed{i+1}": v for i,v in enumerate(means)},
                **{f"se{i+1}": v for i,v in enumerate(errors)},
                screen=int(min(means)>0 and mu>2*se))


def tv(p,q):
    return abs(p-q).sum(-1)/2


def main(root):
    assert __debug__
    out = root/"summary"
    out.mkdir()
    panels, opening, shifts, components, outcomes = [], [], [], [], {}
    for seed in SEEDS:
        cards, blocks, forced, drawn = read(root/str(seed))
        for j, arm in enumerate(ARMS):
            base = 2+26*j
            mix = weights(seed,arm)
            def combine(a):
                # Policy axis is second to last for both probabilities and outcomes.
                line = a[...,base:base+26,:]
                answer = dict(passive=a[...,0,:], reference=a[...,1,:], fit=line[...,25,:],
                              current=line[...,24,:], last=line[...,23,:])
                for name,w in mix.items():
                    answer[name] = np.einsum("...ij,i->...j",line[...,:24,:],w)
                return answer

            policy = combine(cards)
            games = combine(blocks)
            for t in range(25):
                p = cards[:,base+t]
                prev = cards[:,base+max(t-1,0)]
                shifts.append(dict(seed=seed,arm=arm,checkpoint=t,enter=1-p[:,0].mean(),
                    raise_rate=p[:,2:].sum(1).mean(), tv_previous=tv(p,prev).mean(),
                    changed_mode=(p.argmax(1)!=prev.argmax(1)).mean(),
                    history_mass=mix["history"][t] if t<24 else 0,
                    adv1375=blocks[:,0,base+t,0].mean(),net1=blocks[:,1,base+t,0].mean()))
            for name,p in policy.items():
                np.testing.assert_allclose(p.sum(1),1)
                for group,mask in groups().items():
                    opening.append(dict(seed=seed,arm=arm,policy=name,group=group,count=int(mask.sum()),
                        **dict(zip(MOVES,p[mask].mean(0))),tv_fit=tv(p[mask],policy["fit"][mask]).mean(),
                        tv_history=tv(p[mask],policy["history"][mask]).mean()))
                for f,field in enumerate(FIELDS):
                    g = games[name][:,f]
                    payoff = p[drawn]*forced[:,f]
                    key = (arm,field,name)
                    outcomes.setdefault(key,[]).append(np.column_stack((g[:,0],payoff.sum(1))))
                    panels.append(dict(seed=seed,arm=arm,field=field,policy=name,bb=g[:,0].mean(),
                                       vpip=g[:,1].mean(),pfr=g[:,2].mean(),utg=payoff.sum(1).mean()))
                    for group,mask in groups().items():
                        take = mask[drawn]
                        c = payoff[take].sum(0)/N
                        components.append(dict(seed=seed,arm=arm,field=field,policy=name,group=group,
                                               draws=int(take.sum()),**dict(zip(MOVES,c)),total=c.sum()))
    rows=[]
    for (arm,field,name),data in outcomes.items():
        for ref in ("zero","passive","reference","fit","history","last"):
            if name == ref:
                continue
            d = np.array(data)
            if ref!="zero":
                d -= np.array(outcomes[arm,field,ref])
            for i,metric in enumerate(("whole","utg")):
                rows.append(dict(arm=arm,field=field,policy=name,ref=ref,metric=metric,**estimate(d[:,:,i])))
    for label,table in zip(("contrasts","policies","openings","changes","actions"),
                           (rows,panels,opening,shifts,components)):
        save(out/(label+".csv"),table)
    def contrast(field,name,ref):
        return next(r for r in rows if (r["arm"],r["field"],r["policy"],r["ref"],r["metric"])
                    == ("band",field,name,ref,"whole"))
    replace, recent = True,True
    for field in FIELDS:
        h = contrast(field,"history","fit")
        gap = contrast(field,"current","fit")["mean"]
        replace &= bool(h["screen"] and gap>0 and h["mean"] >= gap/2)
        recent &= bool(contrast(field,"recent","history")["screen"])
    print("average learner" if replace else "time weighting" if recent else "action values and feedback")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
