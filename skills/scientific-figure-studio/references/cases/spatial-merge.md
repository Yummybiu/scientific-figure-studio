# Trace one patch group through a merge

Consider an illustrative method that combines each 2 × 2 group of adjacent patches into one output token. Its input is a 4 × 4 grid labeled in row-major order from zero.

~~~text
 0   1 │  2   3
 4   5 │  6   7          0   1
───────┼───────     →    2   3
 8   9 │ 10  11
12  13 │ 14  15
~~~

The top-right cell in the output comes from patches 2, 3, 6 and 7. Following four consecutive IDs would pick the wrong inputs. Keep this block attached to its source, enlarge only the active group and mark the corresponding output position.

When adapting this diagram, verify the packing order in the model code. A spatial index, a channel index and a learned weight have different meanings. Keep input-dependent values distinct from shared parameters. If the actual method packs temporal neighbors or pads the grid, trace that operation instead.
