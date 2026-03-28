#!/usr/bin/env python3
"""Quicksort with multiple pivot strategies."""
import sys,random
def quicksort(arr,pivot='median'):
    if len(arr)<=1: return arr
    if pivot=='random': p=random.choice(arr)
    elif pivot=='median':
        candidates=[arr[0],arr[len(arr)//2],arr[-1]]
        candidates.sort();p=candidates[1]
    else: p=arr[0]
    lo=[x for x in arr if x<p]
    eq=[x for x in arr if x==p]
    hi=[x for x in arr if x>p]
    return quicksort(lo,pivot)+eq+quicksort(hi,pivot)
def main():
    if "--demo" in sys.argv:
        random.seed(42);arr=[random.randint(1,100) for _ in range(20)]
        print(f"Input:  {arr}")
        for strat in ['first','median','random']:
            s=quicksort(list(arr),strat)
            print(f"  {strat:7s}: {s[:10]}...")
    elif len(sys.argv)>1:
        print(quicksort(list(map(int,sys.argv[1:]))))
if __name__=="__main__": main()
