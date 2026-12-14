# A 1/2 bound for unit-demand multicommodity flow on trees

[Read the draft](Tree-flow.pdf) · [Short proof](Proof-notes.pdf) · [Open an issue](https://github.com/FaroukY/tree-flow-half/issues/new)

In [my previous paper](https://arxiv.org/abs/2609.07949), I showed that we can always get at least 2/5 of the value of the LP. The claim in this draft is that we can get **at least 1/2**. Equivalently, the upper bound on the ratio of the LP optimum to the integral optimum improves from 5/2 to 2. The proof is existential.

I gave ChatGPT Astra 6.3 Pro [`ALL_ATTEMPTS_FLATTENED.md`](ALL_ATTEMPTS_FLATTENED.md), a 31 MB file containing my previous paper and a record of ChatGPT Astra 6.2’s attempts to improve the bound. My entire prompt was “Improve the lower bound unconditionally.” Astra 6.3 Pro found the original proof. I take no credit for finding it.

## Help me simplify the proof

I’m still working through the argument. I’d like to get it to the point where a strong undergraduate can sit down and read it from beginning to end.

If you get stuck, [open an issue](https://github.com/FaroukY/tree-flow-half/issues/new) and quote the first sentence where I lost you. That alone is useful. If you see a gap, or if you figured out a simpler way to explain something, I’d love to hear it.

One place I’d particularly like help with is [Section 4](Tree-flow.tex#L481). We split each path in two and color the halves separately. How do we get the two halves to agree without undoing our earlier choices? The [last page of the draft](Tree-flow.pdf) and the [first page of the notes](Proof-notes.pdf) give two ways of doing this. Which did you find easier to follow?

**Please, no slop PRs.** I’d like the exposition to be written by humans, for humans, and preferably readable by humans. Take the time to read and digest the proof. If you spend half an hour trying to understand a paragraph and eventually think “Oh, why didn’t he just say X?”, please send me a PR saying X.

You can [edit the paper](https://github.com/FaroukY/tree-flow-half/edit/main/Tree-flow.tex) or [edit the notes](https://github.com/FaroukY/tree-flow-half/edit/main/Proof-notes.tex) on GitHub and open a pull request. The LaTeX alone is fine. If you help simplify the proof or improve the exposition, feel free to add your name to the “Communicated by” line, or let me know how you’d like to be credited.

## Can we get closer to 2/3?

If you’d like to point your favorite agent at [`ALL_ATTEMPTS_FLATTENED.md`](https://raw.githubusercontent.com/FaroukY/tree-flow-half/main/ALL_ATTEMPTS_FLATTENED.md) and the [current proof](Tree-flow.tex) and see whether it can push 1/2 any closer to 2/3, feel free. If you get somewhere, I’d love to hear about it.

Why stop at 2/3? Take a star with three leaves and unit capacities. Put one unit-weight request between each pair of leaves. The LP can take half of each request, for a total of 3/2. Any two requests share an edge, so we can only take one. This rules out any guarantee above 2/3.

## Files

- [Paper](Tree-flow.pdf) · [LaTeX](Tree-flow.tex) · [Figures and editable Ipe files](figures/) · [Build instructions](BUILDING.md)
- [Proof notes](Proof-notes.pdf) · [LaTeX](Proof-notes.tex). Page 1 gives the whole argument assuming a result of Ercan. Pages 2–3 give a counting proof of the special case we use.
- [Earlier attempts](ALL_ATTEMPTS_FLATTENED.md) · [Raw Markdown, 31 MB](https://raw.githubusercontent.com/FaroukY/tree-flow-half/main/ALL_ATTEMPTS_FLATTENED.md). This archive was compiled on December 11, 2026, before the 1/2 proof. That’s why it still lists 2/5 as the best bound. It includes unsuccessful attempts, counterexamples and code.
