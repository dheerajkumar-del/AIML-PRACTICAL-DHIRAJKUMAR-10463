"""Practical 19: Bayes' Theorem - diagnostic scenario (medical test)."""

def bayes(prior, sensitivity, specificity):
    """P(D|+) = P(+|D)P(D) / P(+)"""
    p_pos_given_d      = sensitivity
    p_pos_given_not_d  = 1 - specificity
    p_pos = p_pos_given_d * prior + p_pos_given_not_d * (1 - prior)      # total probability
    posterior = p_pos_given_d * prior / p_pos
    return p_pos, posterior

prior, sens, spec = 0.01, 0.95, 0.90
print("Scenario: disease prevalence P(D) = 1%, test sensitivity P(+|D) = 95%, specificity P(-|~D) = 90%")
print(f"Prior          P(D)          = {prior:.4f}")
print(f"Likelihood     P(+|D)        = {sens:.4f}")
print(f"False positive P(+|~D)       = {1-spec:.4f}")
p_pos, post = bayes(prior, sens, spec)
print(f"Evidence       P(+)          = {p_pos:.4f}")
print(f"Posterior      P(D|+)        = {post:.4f}  ({post*100:.2f}%)")
p_neg = 1 - p_pos
post_neg = (1 - sens) * prior / p_neg
print(f"Posterior      P(D|-)        = {post_neg:.5f}  ({post_neg*100:.3f}%)")

print("\nEffect of prevalence on P(D|+):")
print(f"{'P(D)':>8} {'P(D|+)':>10}")
for pr in [0.001, 0.01, 0.05, 0.10, 0.30, 0.50]:
    print(f"{pr:8.3f} {bayes(pr, sens, spec)[1]:10.4f}")
