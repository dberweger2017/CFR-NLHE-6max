"""Compare the delta calculation with directly editing a distribution."""
import numpy as np
from analyze import price


def test_price():
    # Facing a bet, free check, no distinct pot target, walk.
    mask = np.array([29,26,13,0])
    refs = np.array([-50,150,0,50])
    p = np.array([[.2,0,.1,.4,.3,0], [0,.5,0,.3,.2,0], [.2,0,.3,.5,0,0], [0]*6])
    chips = np.array([[-50,0,700,-20,400,0], [0,-200,0,300,700,0],
                      [0,0,-300,900,0,0], [0]*6])
    raw = np.zeros((4,10,13))
    raw[:,:,0] = [3]*10
    raw[:,:,1:7] = p[:,None,:]
    raw[:,:,7:] = chips[:,None,:]
    result = price(raw,mask,refs)
    for i, choices in enumerate(((0,2,4),(1,1,4),(0,2,3))):
        for j, label in enumerate(choices,1):
            edited = p[i].copy()
            edited[3] = 0
            edited[label] += p[i,3]
            np.testing.assert_allclose(result[i,:,0]+result[i,:,j],edited@chips[i])
    assert (result[3,:,0] == 50).all() and not result[3,:,1:6].any()
    assert (result[2,:,5] == .5).all()


if __name__=="__main__":
    test_price()
