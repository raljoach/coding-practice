import heapq
# Given a list of scores (index = participant ID) and k, 
# return every index whose score is among the top k distinct scores, 
# in ascending index order. Example: [85, 92, 78, 92, 90], k=3 → 
# top distinct scores 92, 90, 85 → [0, 1, 3, 4]. 
# Handle k=0, k larger than the number of distinct scores, and empty input.

def topK(scores,k):
    count = len(scores)
    if k==0 or count==0:
        return []
    
    if count<k:
        return list(range(count))

    
    set_scores = set(scores)
    list_scores = list(set_scores)
    max_heap = [-value for value in list_scores]
    heapq.heapify(max_heap)

    distinct_count = len(set_scores)
    end = min(k, distinct_count)
    top_scores = set()
    for i in range(end):
        top_scores.add(-heapq.heappop(max_heap))

    indices = []
    for i, score in enumerate(scores):
        if score in top_scores:
            indices.append(i)
    return indices

def topKOld(scores, k):
    count = len(scores)
    if k==0 or count==0:
        return []
    
    if count<k:
        return list(range(count))

    set_scores = set(scores)
    list_scores = list(set_scores)
    sort_again = sorted(list_scores,reverse=True)
    top_k_scores = sort_again[:k]
    top_scores = set(top_k_scores)

    indices = []
    for i, score in enumerate(scores):
        if score in top_scores:
            indices.append(i)
    return indices


##########################
# TESTING
##########################
def _check(name, got, want, score):
    if got == want:
        print(f"PASS {name}")
        return score + 1
    print(f"FAIL {name}: got {got!r}, want {want!r}")
    return score


def main():
    score = 0
    total = 0
    
    try:
        total = total + 1
        test = "k = 0"
        score = _check(
            test,
            (topK([50,20],0)),
            [],
            score)
    except Exception as e:
        print(f"FAIL {test}: {type(e).__name__}: {e}")

    
    
    try:
        total = total + 1
        test = "less than k values"
        score = _check(
            test,
            (topK([50,20],3)),
            [0,1],
            score)
    except Exception as e:
        print(f"FAIL {test}: {type(e).__name__}: {e}")


    
    try:
        total = total + 1
        test = "k larger than number of distinct scores"
        score = _check(
            test,
            (topK([50,20,10,10,20,20,50],5)),
            [0,1,2,3,4,5,6],
            score)
    except Exception as e:
        print(f"FAIL {test}: {type(e).__name__}: {e}")


    
    try:
        total = total + 1
        test = "empty input"
        score = _check(
            test,
            (topK([],3)),
            [],
            score)
    except Exception as e:
        print(f"FAIL {test}: {type(e).__name__}: {e}")

    
    try:
        total = total + 1
        test = "normal input"
        score = _check(
            test,
            (topK([85, 92, 78, 92, 90],3)),
            [0, 1, 3, 4],
            score)
    except Exception as e:
        print(f"FAIL {test}: {type(e).__name__}: {e}")

    print(f"\nScore: {score}/{total}")


if __name__ == "__main__":
    main()


""" FOLLOW-UP
Last piece of the drill — the complexity statement, in your words:
Part 1, the sort version: time complexity?
Part 2, your heapify-then-pop-k version: time complexity?
Part 3, The bounded min-heap variant: time and extra memory?
"""

""" ANSWER:
1. O(nlogn) - sort step
2. O(n) - n insertions, k times searching for max which takes logn each, but when k is small, the n insertions dominates
3. If you only save the top k in a min heap, then you reduce the memory footprint to O(k) while keeping the run time O(n) for inserts
"""
