# Two masks can miss the same count in different places

This synthetic example uses an 8 × 10 grid. Both predictions miss six of the 45 foreground pixels. How many misses coincide?

![Two predictions miss six foreground pixels each. Only two missed locations coincide.](overlap.svg)

The first two panels preserve spatial registration. In the combined view the four blue horizontal marks occur only in A, the four orange vertical marks only in B, and the two crosses in both. Check the union by counting the ten marked cells. The background cells are outside the target. A color-blind reader can use the shapes alone.

For a real experiment, check the image origin, resolution, alignment, label identity and void convention before overlaying any masks. These counts describe missed foreground. A complete overlap score also depends on false positives.
