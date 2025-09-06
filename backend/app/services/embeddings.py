from typing import List


def simple_embedding(text: str, dim: int = 128) -> List[float]:
	vec = [0.0] * dim
	for i, ch in enumerate(text.lower()):
		vec[(i + ord(ch)) % dim] += 1.0
	# L2 normalize
	norm = sum(x * x for x in vec) ** 0.5 or 1.0
	return [x / norm for x in vec]
