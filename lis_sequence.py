import bisect

def lis_sequence(a):
    if not a:
        return []
    tails = []
    tails_idx = []
    prev = [-1]*len(a)
    for i, x in enumerate(a):
        pos = bisect.bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
            tails_idx.append(i)
        else:
            tails[pos] = x
            tails_idx[pos] = i
        if pos > 0:
            prev[i] = tails_idx[pos-1]
    length = len(tails)
    idx = tails_idx[-1]
    res = []
    while idx != -1:
        res.append(a[idx])
        idx = prev[idx]
    res.reverse()
    return res

def main():
    arr = [3,10,2,1,20,4,6,7,8]
    seq = lis_sequence(arr)
    print("Array", arr)
    print("LIS", seq)
    print("Length", len(seq))

if __name__ == "__name__":
    main()
