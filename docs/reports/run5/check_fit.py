"""A change in one street's labels must not affect the opposite optimizer."""
from copy import deepcopy

import numpy as np
import torch

from run5 import dcfr, pilot, split_fit


class Replay:
    def __init__(self):
        rng = np.random.default_rng(42)
        self.rows = np.zeros(2048, dtype=dcfr.dtype(612))
        self.rows["features"] = rng.integers(0,256,(2048,612),dtype=np.uint8)
        self.rows["street"] = np.arange(2048) % 4
        self.rows["legal"] = 7
        self.rows["targets"][:,:3] = rng.normal(size=(2048,3))

    def view(self):
        return self.rows, np.arange(1,2049,dtype=np.float32)


def fit(changed):
    replay = Replay()
    if changed is not None:
        which = (replay.rows["street"] != 0) == changed
        replay.rows["targets"][which,0] += 10
    model = pilot.network(51)
    nets = [model, deepcopy(model)]
    receipt = split_fit(nets, replay, 34, 8)
    indices = np.random.default_rng(34).integers(0,2048,(8,1024))
    assert receipt["pre_draws"] == (indices % 4 == 0).sum()
    assert receipt["updates"] == [8,8]
    return nets


if __name__=="__main__":
    assert __debug__
    torch.set_num_threads(1)
    reference = fit(None)
    for k in (0,1):
        for i, learner in enumerate(fit(k)):
            equal = all(torch.equal(x,y) for x,y in zip(learner.parameters(),reference[i].parameters()))
            assert equal == (i != k)
    print("Both independent optimizer checks passed")
