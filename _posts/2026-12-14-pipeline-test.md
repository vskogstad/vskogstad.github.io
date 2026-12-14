---
title: "Pipeline test (delete me)"
---

Test post to check that math and both kinds of figure render. Delete this file and
`assets/pipeline-test/` when the first real post is up.

Inline math: $$p_i = \frac{e^{z_i/T}}{\sum_j e^{z_j/T}}$$ inside a sentence.

$$
\mathcal{L} = -\sum_i y_i \log p_i
$$

A static figure:

{% include figure.html src="softmax.svg" caption="Softmax of the same logits at three temperatures." %}

An interactive figure:

{% include figure.html src="temperature.html" caption="Drag the slider to change the temperature." height=380 %}
