from dataclasses import dataclass


@dataclass
class RunMetrics:
    label: str
    input_tokens: int
    cached_tokens: int
    output_tokens: int
    turns: int

    @property
    def billable_input(self) -> int:
        return (self.input_tokens - self.cached_tokens) + int(self.cached_tokens * 0.2)

    @property
    def output_to_input_ratio(self) -> float:
        return round(self.output_tokens / max(1, self.billable_input), 3)


def print_comparison(base: RunMetrics, skill: RunMetrics) -> float:
    saved_pct = (1 - skill.billable_input / max(1, base.billable_input)) * 100
    print(f"Comparison      : {base.label} -> {skill.label}")
    print(f"Input reduction : {saved_pct:.1f}% ({base.billable_input} -> {skill.billable_input})")
    print(f"Turns           : {base.turns} -> {skill.turns}")
    print(f"Out/In ratio    : {base.output_to_input_ratio} -> {skill.output_to_input_ratio}")
    return saved_pct


if __name__ == "__main__":
    sample_base = RunMetrics("baseline", input_tokens=42000, cached_tokens=4000, output_tokens=900, turns=9)
    sample_skill = RunMetrics("3-tier-skill", input_tokens=11500, cached_tokens=3000, output_tokens=1100, turns=3)
    print_comparison(sample_base, sample_skill)
