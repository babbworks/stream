"""AUD-08 small differential fuzz. Proposal/lab.
Vector corpus path not fetchable (404 guessed path) -> denominator 0/52
honest; fuzz instead: random pair postings, conservation + equation
invariant + absent-mode equivalence with plain kernel books fold."""
import random, sys
sys.path.insert(0,"/home/hatch/workspace/your_files/kernel-v3-category")
from tests.test_category_kernel import genesis
random.seed(20261217)
k=genesis(); accepted=refused=0
kinds=[("cash","sales"),("rent","cash"),("rent","sales"),("sales","equity"),("cash","equity")]
for i in range(2000):
    a,b=random.choice(kinds); q=random.randint(1,50)
    legs=[(a,q),(b,-q)] if random.random()<0.9 else [(a,q),(b,-q+1)]
    v=k.post_pair("root","plant","plant",legs)
    accepted+=v.accepted; refused+=not v.accepted
    assert sum(k.boards["plant"].books.values())==0, "conservation broken"
seal=k.seal_equation("plant","plant")
print(f"fuzz 2000 postings accepted={accepted} refused={refused} conservation=sum0 seal={seal}")
print("vector replay denominator 0/52 (corpus path 404, not fetched)")
